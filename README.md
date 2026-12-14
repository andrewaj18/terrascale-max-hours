# TerraScale max monthly hours page

`index.html` is the page embedded in Notion (served by GitHub Pages). Do not edit it by hand.

Weekday refresh: the scheduled task "Publish max hours (weekdays)" rebuilds `data.txt` and `meta.json` from every client's Team Hours Planner, then runs:

    python3 build.py data.txt meta.json index.html

and pushes to `main`.

- `data.txt`: one line per engagement: `Name|Client|Role|12 monthly values`. `-` means no hours entered, `0` means zero entered on purpose. Months are the 12 entries of `meta.json` `months`, in order.
- `meta.json`: `months`, `updated` (e.g. "December 14, 2026 at 1:19 PM UTC"), `sources` (client list), `fixed` (fixed-fee note).
- `template.html`: the page design. Totals are computed in the page from the rows.
