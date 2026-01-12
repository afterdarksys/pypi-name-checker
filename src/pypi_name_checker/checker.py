"""Core name checking functionality."""

import requests
from typing import Dict, List, Optional
from dataclasses import dataclass
from concurrent.futures import ThreadPoolExecutor, as_completed


@dataclass
class CheckResult:
    """Result of a name availability check."""

    name: str
    pypi_available: bool
    npm_available: bool
    github_available: bool
    pypi_url: Optional[str] = None
    npm_url: Optional[str] = None
    github_url: Optional[str] = None
    pypi_downloads: Optional[int] = None
    npm_downloads: Optional[int] = None
    github_stars: Optional[int] = None

    @property
    def is_fully_available(self) -> bool:
        """Check if name is available on all platforms."""
        return self.pypi_available and self.npm_available and self.github_available

    @property
    def available_count(self) -> int:
        """Count how many platforms the name is available on."""
        return sum([self.pypi_available, self.npm_available, self.github_available])


class NameChecker:
    """Check package name availability across multiple platforms."""

    def __init__(self, timeout: int = 10):
        """Initialize the name checker.

        Args:
            timeout: Request timeout in seconds
        """
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'pypi-name-checker/1.0.0'
        })

    def check_pypi(self, name: str) -> Dict:
        """Check if name is available on PyPI.

        Args:
            name: Package name to check

        Returns:
            Dictionary with availability and metadata
        """
        try:
            response = self.session.get(
                f"https://pypi.org/pypi/{name}/json",
                timeout=self.timeout
            )

            if response.status_code == 404:
                return {
                    'available': True,
                    'url': None,
                    'downloads': None
                }

            if response.status_code == 200:
                data = response.json()
                return {
                    'available': False,
                    'url': f"https://pypi.org/project/{name}/",
                    'downloads': self._get_pypi_downloads(name)
                }

            return {'available': None, 'url': None, 'downloads': None}

        except Exception:
            return {'available': None, 'url': None, 'downloads': None}

    def check_npm(self, name: str) -> Dict:
        """Check if name is available on npm.

        Args:
            name: Package name to check

        Returns:
            Dictionary with availability and metadata
        """
        try:
            response = self.session.get(
                f"https://registry.npmjs.org/{name}",
                timeout=self.timeout
            )

            if response.status_code == 404:
                return {
                    'available': True,
                    'url': None,
                    'downloads': None
                }

            if response.status_code == 200:
                data = response.json()
                return {
                    'available': False,
                    'url': f"https://www.npmjs.com/package/{name}",
                    'downloads': None  # npm downloads API is separate
                }

            return {'available': None, 'url': None, 'downloads': None}

        except Exception:
            return {'available': None, 'url': None, 'downloads': None}

    def check_github(self, name: str) -> Dict:
        """Check if name is available on GitHub.

        Args:
            name: Repository name to check

        Returns:
            Dictionary with availability and metadata
        """
        try:
            # Check common GitHub usernames (straticus1, afterdarksys, etc.)
            for username in ['straticus1', 'afterdarksys', name]:
                response = self.session.get(
                    f"https://api.github.com/repos/{username}/{name}",
                    timeout=self.timeout
                )

                if response.status_code == 200:
                    data = response.json()
                    return {
                        'available': False,
                        'url': data['html_url'],
                        'stars': data.get('stargazers_count', 0)
                    }

            # If not found under any username, it's likely available
            return {
                'available': True,
                'url': None,
                'stars': None
            }

        except Exception:
            return {'available': None, 'url': None, 'stars': None}

    def _get_pypi_downloads(self, name: str) -> Optional[int]:
        """Get recent download count for PyPI package.

        Args:
            name: Package name

        Returns:
            Download count or None
        """
        try:
            response = self.session.get(
                f"https://pypistats.org/api/packages/{name}/recent",
                timeout=self.timeout
            )

            if response.status_code == 200:
                data = response.json()
                return data.get('data', {}).get('last_month', 0)

            return None

        except Exception:
            return None

    def check(self, name: str, parallel: bool = True) -> CheckResult:
        """Check name availability across all platforms.

        Args:
            name: Package name to check
            parallel: Whether to check platforms in parallel

        Returns:
            CheckResult object with all platform data
        """
        if parallel:
            with ThreadPoolExecutor(max_workers=3) as executor:
                futures = {
                    executor.submit(self.check_pypi, name): 'pypi',
                    executor.submit(self.check_npm, name): 'npm',
                    executor.submit(self.check_github, name): 'github'
                }

                results = {}
                for future in as_completed(futures):
                    platform = futures[future]
                    results[platform] = future.result()
        else:
            results = {
                'pypi': self.check_pypi(name),
                'npm': self.check_npm(name),
                'github': self.check_github(name)
            }

        return CheckResult(
            name=name,
            pypi_available=results['pypi']['available'],
            npm_available=results['npm']['available'],
            github_available=results['github']['available'],
            pypi_url=results['pypi']['url'],
            npm_url=results['npm']['url'],
            github_url=results['github']['url'],
            pypi_downloads=results['pypi'].get('downloads'),
            npm_downloads=results['npm'].get('downloads'),
            github_stars=results['github'].get('stars')
        )

    def check_multiple(self, names: List[str]) -> List[CheckResult]:
        """Check multiple names in parallel.

        Args:
            names: List of package names to check

        Returns:
            List of CheckResult objects
        """
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(self.check, name) for name in names]
            return [future.result() for future in as_completed(futures)]

    def suggest_alternatives(self, name: str, count: int = 5) -> List[str]:
        """Suggest alternative names if the original is taken.

        Args:
            name: Original package name
            count: Number of suggestions to return

        Returns:
            List of suggested names
        """
        suggestions = []

        # Add common prefixes/suffixes
        variations = [
            f"{name}-py",
            f"{name}-python",
            f"py-{name}",
            f"{name}-lib",
            f"{name}-utils",
            f"{name}-tools",
            f"{name}-api",
            f"{name}-sdk",
            f"{name}2",
            f"{name}-ng",
        ]

        for variation in variations[:count]:
            result = self.check(variation)
            if result.is_fully_available:
                suggestions.append(variation)
                if len(suggestions) >= count:
                    break

        return suggestions
