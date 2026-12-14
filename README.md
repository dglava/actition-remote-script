# actition-remote-script

Ableton Live remote script for the [ActitioN 8 button MIDI controller](https://www.actition.net/actition-universal-midi-controllers).
It's created with the 8 button version in mind, since that one fits the Macro
buttons for the Audio Effect Rack in Ableton Live. It can be used with
the 4 and 12 button versions, but it won't visually align that well.

Ableton Live doesn't do "per track MIDI", so I was looking for a convenient
way to achieve that. I'm using the 8 button controller as a switch for
my guitar rig in Ableton Live. With this, I can assign different effects
to the macros, i.e. the buttons on the MIDI controller and toggle them
for each selected (active) track independently, without ever touching
the MIDI mappings. If I want to use the MIDI controller to map it to
other things, it works just as well, since it only controls the Macros
of a device named "Actition".

### Installation

1. Copy the Actition folder to your `Ableton/User Library/Remote Scripts`
2. Open the Ableton Live Settings
2.1. Open "*Tempo & MIDI*"
2.2. Choose "*Actition*" in the Control Surface drop-down menu.
2.3. Add the Actition controller under Input/Output

### How to use

##### Edit the script
You will want to edit the `Actition/Actition.py` file. Edit the MIDI
channel that your controller is using (`MIDI_CHANNEL = 1`). Change the
CC numbers for the buttons that you assigned to your controller (`BUTTON1_CC = 20` etc.).
Depending on what type of CC message you set your controller up to send,
you might want to adjust the `BUTTON1_MOMENTARY = False` setting if
you're using momentary messages.

The `EXP_PEDAL_CC = 14` sets the CC of the connected expression pedal
to your Actition controller.

The `DEVICE_NAME = "Actition"` is the name of the Audio Effects Rack
that the controller binds to.

##### Add an Audio Effect Rack
Either add the preset that comes in this repository (`Actition.adg`) or
rename your Audio Effect Rack to "Actition" or whichever name you set as
the device name in the script. Make sure that you've enabled 10 Macros.

![Screenshot of the Audio Effects Rack](https://raw.githubusercontent.com/dglava/actition-remote-script/refs/heads/master/screenshot.png)

The buttons on your controller correspond to the Macros in the Audio
Effects Rack (see screenshot). The 8 buttons are displayed in 2 rows.
The 2 additional Macros to the right represent a connected expression
pedal (the bottom one). The rightmost top Macro is not used.

The controller works on the selected track.

<hr>

I used [Ableton Live MIDI Remote Scripts, Unofficial Docs](https://midiremotescripts.structure-void.com/)
as a starting point to learn the basics of how it works. I used AI to
elaborate it further and it helped me somewhat figure out how it works,
or at least my script. I wish the unofficial documentation for the Ableton
Live remote script API was more beginner friendly or thorough.
