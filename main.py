#!/usr/bin/env python3
"""Main script to fetch deployments and calculate risk scores."""

import argparse
import sys
import os
from typing import List, Dict, Any, Optional
import json

from riskpy.api_client import ACSAPIClient
from riskpy.config import RiskConfig
from riskpy.risk_calculator import RiskCalculator


def format_risk_output(risk_result: Dict[str, Any], verbose: bool = False, breakdown: bool = False) -> str:
    """Format risk result for output."""
    lines = [
        f"Deployment: {risk_result['deployment_name']}",
        f"  ID: {risk_result['deployment_id']}",
        f"  Namespace: {risk_result.get('namespace', 'N/A')}",
    ]
    
    # Add cluster name if available
    cluster_name = risk_result.get('cluster_name', 'N/A')
    if cluster_name != 'N/A':
        lines.append(f"  Cluster: {cluster_name}")
    
    lines.append(f"  Risk Score: {risk_result['score']:.2f}")

    if breakdown or verbose:
        lines.append("")
        lines.append("  Risk Breakdown:")
        lines.append("")
        
        multipliers = risk_result.get("multipliers", [])
        if not multipliers:
            lines.append("    No risk factors found")
        else:
            for mult in multipliers:
                mult_name = mult.get('name', 'Unknown')
                mult_score = mult.get('score', 1.0)
                mult_weight = mult.get('weight', None)  # Max weight for this multiplier
                
                lines.append(f"    * {mult_name}:")
                lines.append(f"         Score: {mult_score:.2f}")
                if mult_weight:
                    lines.append(f"         Max Weight: {mult_weight:.2f}")
                
                factors = mult.get("factors", [])
                if factors:
                    lines.append(f"         Contributing Factors:")
                    for factor in factors:
                        # Handle different factor formats
                        if isinstance(factor, dict):
                            factor_msg = factor.get('message', str(factor))
                            # Extract policy name and severity if it's a policy violation
                            if "(severity:" in factor_msg:
                                policy_parts = factor_msg.split("(severity:")
                                if len(policy_parts) == 2:
                                    policy_name = policy_parts[0].strip()
                                    severity_part = policy_parts[1].strip().rstrip(")")
                                    lines.append(f"           - Policy: {policy_name}")
                                    lines.append(f"             Severity: {severity_part}")
                                else:
                                    lines.append(f"           - {factor_msg}")
                            else:
                                lines.append(f"           - {factor_msg}")
                        else:
                            lines.append(f"           - {str(factor)}")
                else:
                    lines.append(f"         (No specific factors)")
                lines.append("")
    
    elif verbose:
        lines.append("  Multipliers:")
        for mult in risk_result.get("multipliers", []):
            lines.append(f"    - {mult['name']}: {mult['score']:.2f}")
            for factor in mult.get("factors", [])[:3]:  # Show first 3 factors
                lines.append(f"      • {factor}")

    return "\n".join(lines)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Calculate risk scores for StackRox/ACS deployments"
    )
    parser.add_argument(
        "--base-url",
        default=os.getenv("ROX_ENDPOINT", ""),
        help="Base URL of ACS Central (e.g., https://central.example.com). "
             "Can also be set via ROX_ENDPOINT environment variable.",
    )
    parser.add_argument(
        "--api-token",
        help="API token for authentication (or set ROX_API_TOKEN env var)",
    )
    parser.add_argument(
        "--username",
        help="Username for basic auth (if not using token)",
    )
    parser.add_argument(
        "--password",
        help="Password for basic auth (if not using token)",
    )
    parser.add_argument(
        "--config",
        help="Path to risk config file (default: ./config/baseline.yaml)",
    )
    parser.add_argument(
        "--query",
        help="Search query to filter deployments",
    )
    parser.add_argument(
        "--cluster",
        help="Filter deployments by cluster name or ID",
    )
    parser.add_argument(
        "--namespace",
        help="Filter deployments by namespace name",
    )
    parser.add_argument(
        "--limit",
        type=int,
        help="Maximum number of deployments to process",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=10,
        help="Number of top riskiest deployments to show (default: 10)",
    )
    parser.add_argument(
        "--output",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Show detailed multiplier breakdown",
    )
    parser.add_argument(
        "--breakdown",
        action="store_true",
        help="Show detailed risk breakdown for each deployment (explains how score is calculated)",
    )
    parser.add_argument(
        "--compare-profiles",
        nargs="+",
        metavar="CONFIG_FILE",
        help="Compare risk scores across multiple risk profiles. Provide multiple config file paths. "
             "Outputs a markdown table comparing rankings.",
    )
    parser.add_argument(
        "--no-verify-ssl",
        action="store_true",
        help="Disable SSL certificate verification",
    )

    args = parser.parse_args()

    # Validate base_url
    if not args.base_url:
        print("Error: --base-url is required", file=sys.stderr)
        print("You can also set ROX_ENDPOINT environment variable", file=sys.stderr)
        sys.exit(1)

    # Handle profile comparison mode
    if args.compare_profiles:
        from riskpy.profile_comparison import (
            calculate_risks_for_profiles,
            generate_comparison_table,
            generate_detailed_comparison_table,
        )
        
        # Load baseline config (default or specified)
        try:
            if args.config:
                baseline_config = RiskConfig.from_file(args.config)
            else:
                baseline_config = RiskConfig.from_file(None)
        except FileNotFoundError:
            # Use default config if none specified
            baseline_config = RiskConfig.from_file(None)
        except Exception as e:
            print(f"Error loading baseline configuration: {e}", file=sys.stderr)
            sys.exit(1)
        
        # Load all profile configs
        profiles = []
        for profile_path in args.compare_profiles:
            try:
                profile_config = RiskConfig.from_file(profile_path)
                # Get profile name from filename
                basename = os.path.basename(profile_path)
                profile_name = basename.replace("risk-config-", "").replace(".yaml", "").replace("risk-config", "baseline")

                if profile_name == "baseline":
                    profile_name = "Default"
                else:
                    # Capitalize and format name (handles both old and new naming)
                    profile_name = profile_name.replace("-", " ").replace("_", " ").title()

                profiles.append({
                    "name": profile_name,
                    "config": profile_config,
                    "path": profile_path
                })
            except Exception as e:
                print(f"Warning: Error loading profile {profile_path}: {e}", file=sys.stderr)
                continue
        
        if not profiles:
            print("Error: No valid profiles loaded", file=sys.stderr)
            sys.exit(1)
        
        # Add baseline to profiles list
        all_profiles = [{"name": "Baseline", "config": baseline_config}] + profiles
        
        # Initialize API client
        try:
            client = ACSAPIClient(
                base_url=args.base_url,
                api_token=args.api_token,
                username=args.username,
                password=args.password,
                verify_ssl=not args.no_verify_ssl,
            )
        except Exception as e:
            print(f"Error initializing API client: {e}", file=sys.stderr)
            sys.exit(1)
        
        # Build search query
        query_parts = []
        if args.query:
            query_parts.append(args.query)
        if args.cluster:
            query_parts.append(f"Cluster:{args.cluster}")
        if args.namespace:
            query_parts.append(f"Namespace:{args.namespace}")
        search_query = "+".join(query_parts) if query_parts else None
        
        # Fetch deployments
        print("Fetching deployments...", file=sys.stderr)
        try:
            deployments = client.list_deployments(query=search_query, limit=args.limit)
            print(f"Found {len(deployments)} deployments", file=sys.stderr)
        except Exception as e:
            print(f"Error fetching deployments: {e}", file=sys.stderr)
            sys.exit(1)
        
        # Fetch risk data for all deployments
        print("Fetching risk data...", file=sys.stderr)
        risk_data_map = {}
        for deployment in deployments:
            deployment_id = deployment.get("id")
            if deployment_id:
                try:
                    risk_data = client.get_deployment_with_risk(deployment_id)
                    risk_data_map[deployment_id] = risk_data
                except Exception as e:
                    print(f"Warning: Error fetching risk for {deployment.get('name', deployment_id)}: {e}", file=sys.stderr)
                    risk_data_map[deployment_id] = {"deployment": deployment, "risk": None}
        
        # Calculate risks for all profiles
        print("Calculating risk scores for all profiles...", file=sys.stderr)
        results = calculate_risks_for_profiles(deployments, all_profiles, risk_data_map)
        
        # Generate comparison table
        print("\n" + "="*80, file=sys.stderr)
        print("Risk Profile Comparison", file=sys.stderr)
        print("="*80 + "\n", file=sys.stderr)
        
        if args.verbose:
            # Detailed table with scores
            table = generate_detailed_comparison_table(
                results, profiles, baseline_profile_name="Baseline", top_n=args.top
            )
        else:
            # Simple table with ranks only
            table = generate_comparison_table(
                results, profiles, baseline_profile_name="Baseline", top_n=args.top
            )
        
        print(table)
        
        # Summary statistics
        print("\n" + "="*80, file=sys.stderr)
        print("Summary Statistics", file=sys.stderr)
        print("="*80, file=sys.stderr)
        for profile in all_profiles:
            profile_name = profile["name"]
            scores = [
                r["profiles"][profile_name]["score"]
                for r in results.values()
                if profile_name in r["profiles"]
            ]
            if scores:
                avg_score = sum(scores) / len(scores)
                max_score = max(scores)
                min_score = min(scores)
                print(f"{profile_name}:", file=sys.stderr)
                print(f"  Average Score: {avg_score:.2f}", file=sys.stderr)
                print(f"  Max Score: {max_score:.2f}", file=sys.stderr)
                print(f"  Min Score: {min_score:.2f}", file=sys.stderr)
        
        return

    # Normal mode - single profile
    # Load configuration
    try:
        config = RiskConfig.from_file(args.config)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error loading configuration: {e}", file=sys.stderr)
        sys.exit(1)

    # Initialize API client
    try:
        client = ACSAPIClient(
            base_url=args.base_url,
            api_token=args.api_token,
            username=args.username,
            password=args.password,
            verify_ssl=not args.no_verify_ssl,
        )
    except Exception as e:
        print(f"Error initializing API client: {e}", file=sys.stderr)
        sys.exit(1)

    # Initialize risk calculator
    calculator = RiskCalculator(config)

    # Build search query from flags
    query_parts = []
    if args.query:
        query_parts.append(args.query)
    if args.cluster:
        # Try cluster name first, then cluster ID
        query_parts.append(f"Cluster:{args.cluster}")
    if args.namespace:
        query_parts.append(f"Namespace:{args.namespace}")
    
    search_query = "+".join(query_parts) if query_parts else None

    # Fetch deployments
    print("Fetching deployments...", file=sys.stderr)
    if search_query:
        print(f"Using search query: {search_query}", file=sys.stderr)
    try:
        deployments = client.list_deployments(query=search_query, limit=args.limit)
        print(f"Found {len(deployments)} deployments", file=sys.stderr)
    except Exception as e:
        print(f"Error fetching deployments: {e}", file=sys.stderr)
        sys.exit(1)

    # Calculate risk for each deployment
    print("Calculating risk scores...", file=sys.stderr)
    risk_results = []

    for deployment in deployments:
        deployment_id = deployment.get("id")
        if not deployment_id:
            continue

        try:
            # Get deployment with risk data
            risk_data = client.get_deployment_with_risk(deployment_id)
            # Calculate risk using our calculator
            risk_result = calculator.calculate_risk(deployment, risk_data)
            risk_results.append(risk_result)
        except Exception as e:
            print(
                f"Warning: Error calculating risk for deployment {deployment.get('name', deployment_id)}: {e}",
                file=sys.stderr,
            )
            continue

    # Sort by risk score (highest first)
    risk_results.sort(key=lambda x: x["score"], reverse=True)

    # Take top N
    top_results = risk_results[: args.top]

    # Output results
    if args.output == "json":
        output = {
            "total_deployments": len(risk_results),
            "top_risky": top_results,
        }
        print(json.dumps(output, indent=2))
    else:
        print(f"\nTop {len(top_results)} Riskiest Deployments:\n")
        for i, result in enumerate(top_results, 1):
            print(f"{i}. {format_risk_output(result, verbose=args.verbose, breakdown=args.breakdown)}\n")


if __name__ == "__main__":
    main()

