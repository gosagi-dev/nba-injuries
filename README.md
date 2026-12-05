# פציעות NBA (nba-injuries)

Hebrew RTL static site. Every NBA player on the current injury report, filter by team / body part / status, expected return, team statements, and estimates by Dr. Ribu Thomas PT, DPT (@Ribu18 on X). Built 2026-12-05 from the structure of the Maccabi Haifa site (copy in ../haifa-original/).

## Files
- index.html, style.css, app.js: the page. Dictionaries (Hebrew injury names, body regions) are at the top of app.js.
- data/injuries.json: the data. players[] -> {id (ESPN athlete id), n, team, pos, inj[]}. Injury: status, from (start date if known), upd (last report), type/loc/det/side (ESPN), ret (current ESPN estimate), ret0 (first estimate seen, for "forecast vs actual"), end (return date, "" while hurt), club (team statement, Hebrew), note (Hebrew summary), rb/rbd/rbu (Ribu18 estimate, date, post URL), src.
- build.py: writes data.js from data/injuries.json. Run after every data change.
- tools/: one-off scripts that created the seed data.

## Sources
- ESPN injury feed: https://site.api.espn.com/apis/site/v2/sports/basketball/nba/injuries (reachable only from the browser, not from the shell).
- Injury news on X: x.com/ShamsCharania, x.com/Rotowirenba, x.com/UnderdogNBA and x.com/NBAInjuryAlert (Sagi added them, 2026-12-05). News reports, not team statements unless they quote the team.
- Dr. Ribu Thomas: x.com/Ribu18 (needs a logged-in X session in Chrome "Browser 1"). Search: from:Ribu18 🏀 since:<date>.
- Team official sites and X accounts: to be added to the daily update.

## Rules
- Record only what a source says. Team statement only when the team itself said it. Ribu18 text is his estimate.
- When a player leaves the report, set end = that date (do not delete the row) so the dashboard can compare ret0 vs actual.
