# Changelog

## 3.1.3

- The dashboard marks cached router service and MAVLink sample readings
  **Last observed** when a refresh is overdue. It shows the last read time
  and returns to live status when the next observation succeeds.

## 3.1.2

- The standalone dashboard updater reports failure if both the download and
  local build fail. The previous dashboard stays in place and the command can
  be retried after the release becomes reachable.
- Dashboard setup reports failure when systemd cannot enable or start the
  dashboard service.

See [GitHub Releases](https://github.com/alireza787b/mavlink-anywhere/releases)
for earlier versions.
