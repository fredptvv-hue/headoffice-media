# Head Office content playbook

The weekly content run reads this before making anything.

## Goal
Grow @headoffice.app (Instagram account 17841452406424060) and get men using https://head-office.netlify.app.
Six week target from 18 Dec 2026: 20,000 followers stretch, 2,000 to 3,000 floor.
Optimise for shares and saves: "send this to your mate" posts, relatable humour, the Dave series, quick useful tips.

## Rules that never bend
- Faceless account. No real people, no faces, no photos of Fred. Stick figures and text only.
- Never post to fredd_pt (17841417633673947) from Head Office work.
- No copyrighted characters, brands or song lyrics. Original music only (tools/music/gen.py).
- Never use dashes (em dashes or hyphens as connectors) in captions or on screen text.
- Feed must feel lighter: roughly 3 light or funny posts for every 1 serious one.
- Never mention AI or Anthropic. Skipper is "your mate in the app".
- Safety: anything about crisis points to Samaritans 116 123 (free, any time) and 999 if in danger now. Never mention methods. No diet, weight or medication advice.
- Do not make content about breakups, grief or "I'm fine mate" style heavy personal themes without Fred asking.

## Cadence
Two posts a day plus one story: midday (12:13) and evening (18:43), both slot entries in schedule.json.
schedule.json entries: {"date":"YYYY-MM-DD","slot":"midday"|"evening","type":"image"|"carousel"|"reel"|"story","files":[...],"caption":"..."}
Files live in posts/ and are served from https://fredptvv-hue.github.io/headoffice-media/posts/
Reels: 1080x1920, 30fps, H.264, one of afro.wav, house.wav, hiphop.wav (or calm.wav for serious posts) muxed in (0.5s fade in, 1.5s fade out). Stories: 1080x1920 jpg named YYYY-MM-DD-story.jpg.

## Tools
- tools/images_and_stories.py, tools/carousels.py: quote cards, carousels, stories (PIL).
- tools/reels.py, tools/fun_reels.py: stick figure reels.
- tools/skit.py, tools/skit_more.py: Dave episodes (run with an episode number).
- tools/music/gen.py: makes lofi.wav and calm.wav (run inside tools/music).
- tools/music/beats.py: makes afro.wav (Afrobeats), house.wav and hiphop.wav (rap beat). Rotate these for most reels and stories. Keep calm.wav for anything serious or about crisis. All music is original, never use real songs.
Copy and adapt an existing scene rather than starting from nothing. Always render a contact sheet and look at it before encoding.

## Weekly run checklist
1. Pull last 7 days of Instagram stats for 17841452406424060 via Windsor (followers_count, per post reach, shares, saves). Note what did best.
2. Make the next 7 days that have no entries yet (2 posts plus 1 story each day), leaning into what performed.
3. Add entries to schedule.json, commit and push to main.
4. Check every new URL returns 200 with the right content type.
5. Message Fred: follower count vs goal, top post, what's booked, anything that needs him.
