import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class DashboardUpdateTests(unittest.TestCase):
    def test_interrupted_download_leaves_previous_dashboard_pending(self):
        result = subprocess.run(
            [
                "bash",
                "-c",
                """
                source lib/dashboard.sh
                is_dashboard_installed() { return 0; }
                get_dashboard_version() { echo 'MAVLink Anywhere v3.0.10 (built fixture)'; }
                ma_command_exists() { [[ "$1" != go ]]; }
                setup_dashboard_service() { echo 'Unexpected service setup'; }
                maybe_configure_dashboard_ufw() { return 0; }
                curl() {
                    while [[ $# -gt 0 && "$1" != -o ]]; do shift; done
                    [[ $# -ge 2 ]] || return 2
                    head -c 1024 /dev/zero > "$2"
                    return 18
                }
                install_dashboard
                """,
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=10,
        )

        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("Dashboard update incomplete. Previous version:", result.stdout)
        self.assertNotIn("Unexpected service setup", result.stdout)


if __name__ == "__main__":
    unittest.main()
