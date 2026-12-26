# Balloon Pop Skybound

A small desktop menu app with a pastel, 16-bit-inspired look. It uses Python's
standard-library Tkinter toolkit; no pip packages or Git installation are required.

## Run

After extracting the downloaded ZIP, double-click the launcher for your system:

- Windows: `run.bat`
- macOS: `Run_Pastel_Quest.command`
- Linux: `Run_Pastel_Quest`

Python 3.10 or newer with Tkinter is required. Most Python desktop installers
include Tkinter. On Debian or Ubuntu, install the OS package `python3-tk` if
Tkinter is missing. The launchers start the app directly and do not open a
command prompt that requires typing commands. You can also run
`python app/main.py` from a terminal for development.

## Play

Select **Boss Campaign** from the menu. Steer the plane with **W**, **A**, **S**,
and **D** (or the arrow keys); the plane fires automatically. Pop balloons to
score and charge the blue special meter. Press **Space** when it is full to
clear all on-screen balloons except bosses. The health bar starts at three;
missed or colliding balloons cost one health. A balloon that escapes the left
edge or collides with the plane costs one health, except target balloons are
safe to fly through. Press **Escape** to pause. Continue resumes the flight;
Exit returns to the main menu. After game over, Fly Again starts a fresh game.
Endless mode also offers the option to submit a high score.

Metal balloons have visible armor plates and take three shots. Wiggly balloons
have animal faces and smoothly drift up and down. Target balloons do not hurt
the plane on contact; shoot them to pop them. The book in the main menu lists
the balloon types, power-ups, bosses, and controls.

Each run opens with a short General B. briefing, shown in a typewriter-style
dialogue box as the plane flies in. Boss introductions use the same cutscene,
gliding the plane back to the left-center while the boss enters; movement and
shooting resume after the dialogue fades.

## Skybound campaign

After 15 pops, fight 13 bosses with 17 seconds of regular flight between
encounters. The new bosses are Breeze, Orbit, Bishop, Tide, Forge, Loom,
Viper, Eclipse, Prism and Tempest. Battle remains the finale. A victory
repairs one heart and awards a time-based bonus. Finish to unlock endless play.
Red eyes warn of an attack. A gold ring means temporary protection.

There are 25 balloon types across five difficulty tiers. Open Guide & Records
and use Next to browse enemy markings, abilities, health and boss tactics.
Tier increases after every third boss. Later encounters mix in earlier enemies.

Drops now include Plasma (double damage), Barrier (damage immunity), Magnet
(pickup attraction) and Battery (+40 charge). Double Shot keeps a forward
shot and alternates the diagonal. Hearts can add up to three bonus HP before
upgrades. Hostile ammunition gives 3 charge per pop, regular balloons give 10.

## Hangar

Select a part to preview it on the aircraft. Install unlocked parts left to
right. Each branch ends in a part requiring another branch. Upgrades apply
automatically on future flights. A new profile starts with 20 credits, enough
for one starting part. Each lifetime pop adds one credit and each boss adds
18. Previous records count. Purchases are permanent on this profile.

- Guns add barrels, shot speed, fire rate, aim tolerance and a railgun volley.
- Hull adds armor, health, hit recovery and one revival per flight.
- Engine adds swept wings, higher speed and frost resistance.
- Energy adds a luminous exhaust, faster charge and boss damage on special.
- Support adds wing pods, wider pickup range, improved drops and boss repairs.

Run tests with `python -m unittest discover -s tests -v`. For a repeatable
automated balance check run `python tools/balance.py` from the project root.

Open **Controls** from the main screen to switch movement between WASD and the
arrow keys. Settings, controls, the flight guide, records, and contact details
are shown within the main screen, with a short screen transition between pages.
Hold **Shift** while clicking **Boss Campaign** to enable developer mode for
that run. Press **Escape** to pause and open Developer Tools to add 50 score,
spawn the next boss, or toggle permanent power-ups for the run.

## Configure

- Replace `EMAIL` and `WEBSITE_URL` in `app/ui/contact_window.py` with your
  contact details. The GitHub link is set to the supplied repository.
- Replace `YOURNAME` in `app/ui/main_window.py` with your Buy Me a Coffee name.
- **Update App** downloads the latest `main` branch archive, validates and stages
  the app files, installs them with backups, then restarts the app. It does not
  require Git and leaves other files in the extracted folder alone.
- If the GitHub repository is private, authenticate with `gh auth login` or set
  `RETRO_PASTEL_GITHUB_TOKEN` to a token with read-only Contents access. Public
  repositories can update without a token.

## Project layout

```text
app/
	main.py
	game/
		plane_game.py
	ui/
		main_window.py
		controls_window.py
		settings_window.py
		contact_window.py
	services/
		updater.py
```

Power-up timers, the reference book, and persistent stats are kept in the
already-updatable game and main-window modules so existing app copies can
receive this release without a separate bootstrap step.

The app uses only Python standard-library modules; there is no `pip install`
step or dependency list to maintain.





<img width="550" height="423" alt="Baloon Pop Game" src="https://github.com/user-attachments/assets/3f96a3cc-0a15-48d7-adb7-846fc9d52c21" />


<img width="652" height="307" alt="Coffee_Background" src="https://github.com/user-attachments/assets/986b2857-ea9d-441e-bac8-34dae98d2daf" />

