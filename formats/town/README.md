# "In this town" 3D episodes (the owner's chosen format from 25 Dec 2026: two a day, alongside three races)
`./make.sh` builds the episode in this folder into out.mp4 in the repo root; then `./host.sh SLUG` from the root.
First episode (posted, lie-shrinking): this code as committed. NEVER repost it.

Each new episode needs a NEW story: copy this folder to formats/town-episodes/SLUG (then fix the two `..` paths:
kit.py lives in formats/, out.mp4 goes in the repo root), and change:
- tts.py: the lines L (and which line numbers get the higher "shrunk" pitch)
- town.html: characters, props, camera shots, line start times ST, scene cuts CUTS, effect times, end question
- mix.py: the sound effects, which are timed to that story
Recipe: "In this town, every time/everybody <one strange rule>." 3 quick examples, then the narrator says they are
the exception, gets caught, twist, question for comments. 20-30 s. Original characters only: blocky toy-like people with our own faces (the owner asked for this look on 25 Dec), a crowd,
mountains and one big caption word at a time. No actual Roblox avatars or logos, brands,
real people or other creators' scripts or sounds. Light and family-friendly.
Check before posting: `python3 film.py s 1 5 9 ...` writes stills s0.jpg, s1.jpg ...; look at them for blocked
faces, clipped text and props in front of the camera (the common mistakes).

## Voice and story (owner, 25 Dec 15:46)
Narrator: American male (voice 5 in tts.py), fast (speed 1.22), no pitch shift; keep it for every episode. British spelling in titles.
It is not a copy of any creator's voice; never clone one.
Story, like the popular ones but always our own premise and script: the rule in the first sentence and visible in frame one;
then quick examples every 2-3 s, each bigger than the last; then "But one day..." the rule hits the narrator; a twist, and
cut on a cliffhanger. Short sentences, no filler. Never reuse another creator's premise (for example "everything almost
happens"), lines or sounds.
ST and CUT in town.html must be set from the new line lengths in lines.json, so there are no long silences.

## Hero (owner approved 25 Dec 15:58)
Pip is the narrator of every episode: chr('#12b3a6','hero') in town.html (the `red` variable): brown curly hair, teal jumper,
purple and yellow scarf, yellow wellies, moving eyebrows. Keep Pip's look the same; other characters can change.

Before writing a new story, check the top of today's trends/YYYY-MM-DD.md for a READY episode for your slot.
