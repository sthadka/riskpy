"""API client for StackRox/ACS Central."""

import os
import requests
from typing import List, Dict, Optional, Any
from urllib.parse import urljoin


class ACSAPIClient:
    """Client for interacting with StackRox/ACS Central API."""

    def __init__(
        self,
        base_url: str,
        api_token: Optional[str] = None,
        username: Optional[str] = None,
        password: Optional[str] = None,
        verify_ssl: bool = True,
    ):
        """
        Initialize the ACS API client.

        Args:
            base_url: Base URL of the ACS Central instance (e.g., https://central.example.com)
            api_token: API token for authentication (preferred)
            username: Username for basic auth (if no token)
            password: Password for basic auth (if no token)
            verify_ssl: Whether to verify SSL certificates
        """
        if not base_url:
            raise ValueError("base_url cannot be empty")
        
        # Ensure base_url has a scheme
        if not base_url.startswith(("http://", "https://")):
            base_url = f"https://{base_url}"
        
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.verify = verify_ssl

        # Set up authentication
        if api_token:
            self.session.headers["Authorization"] = f"Bearer {api_token}"
        elif username and password:
            self.session.auth = (username, password)
        else:
            # Try to get from environment
            token = os.getenv("ROX_API_TOKEN")
            if token:
                self.session.headers["Authorization"] = f"Bearer {token}"
            else:
                raise ValueError(
                    "Must provide either api_token or (username, password), "
                    "or set ROX_API_TOKEN environment variable"
                )

        self.session.headers["Content-Type"] = "application/json"

    def _get(self, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """Make a GET request to the API."""
        url = urljoin(self.base_url, endpoint)
        response = self.session.get(url, params=params)
        response.raise_for_status()
        return response.json()

    def _post(self, endpoint: str, data: Optional[Dict] = None) -> Dict[str, Any]:
        """Make a POST request to the API."""
        url = urljoin(self.base_url, endpoint)
        response = self.session.post(url, json=data)
        response.raise_for_status()
        return response.json()

    def list_deployments(
        self, query: Optional[str] = None, limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        List all deployments.

        Args:
            query: Search query string (optional)
            limit: Maximum number of deployments to return

        Returns:
            List of deployment dictionaries
        """
        params = {}
        if query:
            params["query"] = query
        if limit:
            params["pagination.limit"] = limit

        response = self._get("/v1/deployments", params=params)
        return response.get("deployments", [])

    def get_deployment_with_risk(self, deployment_id: str) -> Dict[str, Any]:
        """
        Get a deployment with its risk information.

        Args:
            deployment_id: Deployment ID

        Returns:
            Dictionary containing deployment and risk information
        """
        return self._get(f"/v1/deploymentswithrisk/{deployment_id}")

    def list_deployments_with_process_info(
        self, query: Optional[str] = None, limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        List deployments with process information.

        Args:
            query: Search query string (optional)
            limit: Maximum number of deployments to return

        Returns:
            List of deployment dictionaries with process info
        """
        params = {}
        if query:
            params["query"] = query
        if limit:
            params["pagination.limit"] = limit

        response = self._get("/v1/deploymentswithprocessinfo", params=params)
        return response.get("deployments", [])

    def count_deployments(self, query: Optional[str] = None) -> int:
        """
        Count deployments matching a query.

        Args:
            query: Search query string (optional)

        Returns:
            Number of deployments
        """
        params = {}
        if query:
            params["query"] = query

        response = self._get("/v1/deploymentscount", params=params)
        return response.get("count", 0)

    def get_all_deployments_with_risk(
        self, query: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Get all deployments with their risk information.

        This method fetches all deployments and then gets risk for each.
        Note: This may be slow for large numbers of deployments.

        Args:
            query: Search query string (optional)

        Returns:
            List of dictionaries containing deployment and risk information
        """
        deployments = self.list_deployments(query=query)
        results = []

        for deployment in deployments:
            deployment_id = deployment.get("id")
            if deployment_id:
                try:
                    result = self.get_deployment_with_risk(deployment_id)
                    results.append(result)
                except requests.HTTPError as e:
                    # Skip deployments that don't have risk data
                    if e.response.status_code != 404:
                        raise
                    # Deployment exists but no risk calculated yet
                    results.append(
                        {
                            "deployment": deployment,
                            "risk": None,
                        }
                    )

        return results

