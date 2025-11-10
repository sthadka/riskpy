"""Profile comparison utilities for generating markdown comparison tables."""

from typing import List, Dict, Any, Optional
from riskpy.config import RiskConfig
from riskpy.risk_calculator import RiskCalculator


def calculate_risks_for_profiles(
    deployments: List[Dict[str, Any]],
    profiles: List[Dict[str, Any]],
    risk_data_map: Dict[str, Dict[str, Any]]
) -> Dict[str, Dict[str, Any]]:
    """
    Calculate risk scores for all deployments using all profiles.
    
    Args:
        deployments: List of deployment dictionaries
        profiles: List of profile dictionaries with 'name' and 'config' keys (includes baseline)
        risk_data_map: Map of deployment_id -> risk_data from API
    
    Returns:
        Dictionary mapping deployment_id -> {
            'deployment': deployment_dict,
            'profiles': {
                'profile_name': {
                    'score': float,
                    'rank': int
                }
            }
        }
    """
    results = {}
    
    # Initialize calculators for each profile (including baseline)
    calculators = {}
    for profile in profiles:
        calculators[profile['name']] = RiskCalculator(profile['config'])
    
    # Calculate risk for each deployment with each profile
    for deployment in deployments:
        deployment_id = deployment.get("id")
        if not deployment_id:
            continue
        
        risk_data = risk_data_map.get(deployment_id, {"deployment": deployment, "risk": None})
        
        # Prefer deployment from risk_data_map as it has more complete information
        # (including clusterName from get_deployment_with_risk endpoint)
        deployment_obj = risk_data.get("deployment", deployment)
        
        if deployment_id not in results:
            results[deployment_id] = {
                "deployment": deployment_obj,
                "profiles": {}
            }
        
        # Calculate with each profile
        for profile_name, calculator in calculators.items():
            try:
                risk_result = calculator.calculate_risk(deployment_obj, risk_data)
                results[deployment_id]["profiles"][profile_name] = {
                    "score": risk_result.get("score", 0.0)
                }
            except Exception as e:
                # If calculation fails, set score to 0
                results[deployment_id]["profiles"][profile_name] = {
                    "score": 0.0,
                    "error": str(e)
                }
    
    # Calculate rankings for each profile (including baseline)
    for profile_name in calculators.keys():
        # Get all scores for this profile
        profile_scores = []
        for deployment_id, result in results.items():
            if profile_name in result["profiles"]:
                profile_scores.append({
                    "deployment_id": deployment_id,
                    "score": result["profiles"][profile_name]["score"]
                })
        
        # Sort by score (descending)
        profile_scores.sort(key=lambda x: x["score"], reverse=True)
        
        # Assign ranks (handle ties - same score gets same rank)
        current_rank = 1
        prev_score = None
        for idx, item in enumerate(profile_scores):
            score = item["score"]
            if prev_score is not None and score < prev_score:
                current_rank = idx + 1
            results[item["deployment_id"]]["profiles"][profile_name]["rank"] = current_rank
            prev_score = score
    
    return results


def generate_comparison_table(
    results: Dict[str, Dict[str, Any]],
    profiles: List[Dict[str, Any]],
    baseline_profile_name: str = "Baseline",
    top_n: Optional[int] = None
) -> str:
    """
    Generate a markdown table comparing risk rankings across profiles.
    
    Args:
        results: Results from calculate_risks_for_profiles
        profiles: List of profile dictionaries
        baseline_profile_name: Name for the baseline profile
        top_n: Only show top N deployments (by baseline score)
    
    Returns:
        Markdown table as string
    """
    # Get all profile names (including baseline)
    profile_names = [baseline_profile_name] + [p["name"] for p in profiles]
    
    # Convert results to list and sort by baseline score
    results_list = []
    for deployment_id, result in results.items():
        baseline_score = result["profiles"].get(baseline_profile_name, {}).get("score", 0.0)
        baseline_rank = result["profiles"].get(baseline_profile_name, {}).get("rank", 0)
        
        deployment = result["deployment"]
        # Try both camelCase and snake_case for cluster name
        cluster_name = deployment.get("clusterName") or deployment.get("cluster_name") or "N/A"
        
        results_list.append({
            "deployment_id": deployment_id,
            "deployment_name": deployment.get("name", "Unknown"),
            "namespace": deployment.get("namespace", "N/A"),
            "cluster": cluster_name,
            "baseline_score": baseline_score,
            "baseline_rank": baseline_rank,
            "profiles": result["profiles"]
        })
    
    # Sort by baseline score (descending)
    results_list.sort(key=lambda x: x["baseline_score"], reverse=True)
    
    # Take top N if specified
    if top_n:
        results_list = results_list[:top_n]
    
    # Build markdown table
    lines = []
    
    # Header
    header = "| Rank | Deployment | Namespace | Cluster | Baseline Score | Baseline Rank |"
    for profile in profiles:
        header += f" {profile['name']} Rank |"
    lines.append(header)
    
    # Separator
    separator = "|" + "|".join(["---"] * (6 + len(profiles))) + "|"
    lines.append(separator)
    
    # Rows
    for idx, result in enumerate(results_list, 1):
        deployment_name = result["deployment_name"]
        namespace = result["namespace"]
        cluster = result["cluster"]
        baseline_score = result["baseline_score"]
        baseline_rank = result["baseline_rank"]
        
        # Truncate long deployment names only (keep namespace and cluster full)
        if len(deployment_name) > 40:
            deployment_name = deployment_name[:37] + "..."
        
        row = f"| {idx} | {deployment_name} | {namespace} | {cluster} | {baseline_score:.2f} | {baseline_rank} |"
        
        for profile in profiles:
            profile_name = profile["name"]
            rank = result["profiles"].get(profile_name, {}).get("rank", "-")
            row += f" {rank} |"
        
        lines.append(row)
    
    return "\n".join(lines)


def generate_detailed_comparison_table(
    results: Dict[str, Dict[str, Any]],
    profiles: List[Dict[str, Any]],
    baseline_profile_name: str = "Baseline",
    top_n: Optional[int] = None
) -> str:
    """
    Generate a detailed markdown table with scores and ranks for all profiles.
    
    Args:
        results: Results from calculate_risks_for_profiles
        profiles: List of profile dictionaries
        baseline_profile_name: Name for the baseline profile
        top_n: Only show top N deployments (by baseline score)
    
    Returns:
        Markdown table as string
    """
    # Get all profile names (including baseline)
    profile_names = [baseline_profile_name] + [p["name"] for p in profiles]
    
    # Convert results to list and sort by baseline score
    results_list = []
    for deployment_id, result in results.items():
        baseline_score = result["profiles"].get(baseline_profile_name, {}).get("score", 0.0)
        baseline_rank = result["profiles"].get(baseline_profile_name, {}).get("rank", 0)
        
        deployment = result["deployment"]
        # Try both camelCase and snake_case for cluster name
        cluster_name = deployment.get("clusterName") or deployment.get("cluster_name") or "N/A"
        
        results_list.append({
            "deployment_id": deployment_id,
            "deployment_name": deployment.get("name", "Unknown"),
            "namespace": deployment.get("namespace", "N/A"),
            "cluster": cluster_name,
            "baseline_score": baseline_score,
            "baseline_rank": baseline_rank,
            "profiles": result["profiles"]
        })
    
    # Sort by baseline score (descending)
    results_list.sort(key=lambda x: x["baseline_score"], reverse=True)
    
    # Take top N if specified
    if top_n:
        results_list = results_list[:top_n]
    
    # Build markdown table
    lines = []
    
    # Header
    header = "| Rank | Deployment | Namespace | Baseline Score | Baseline Rank |"
    for profile in profiles:
        header += f" {profile['name']} Score | {profile['name']} Rank |"
    lines.append(header)
    
    # Separator
    separator = "|" + "|".join(["---"] * (5 + len(profiles) * 2)) + "|"
    lines.append(separator)
    
    # Rows
    for idx, result in enumerate(results_list, 1):
        deployment_name = result["deployment_name"]
        namespace = result["namespace"]
        baseline_score = result["baseline_score"]
        baseline_rank = result["baseline_rank"]
        
        # Truncate long deployment names only (keep namespace full)
        if len(deployment_name) > 40:
            deployment_name = deployment_name[:37] + "..."
        
        row = f"| {idx} | {deployment_name} | {namespace} | {baseline_score:.2f} | {baseline_rank} |"
        
        for profile in profiles:
            profile_name = profile["name"]
            score = result["profiles"].get(profile_name, {}).get("score", 0.0)
            rank = result["profiles"].get(profile_name, {}).get("rank", "-")
            row += f" {score:.2f} | {rank} |"
        
        lines.append(row)
    
    return "\n".join(lines)

