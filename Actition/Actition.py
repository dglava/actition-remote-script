# actition-remote-script
# Copyright (C) 2026 Dino Duratović <dinomol at mail dot com>
# This file is part of actition-remote-script.
#
# Actition-remote-script is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License,
# or (at your option) any later version.
#
# Actition-remote-script is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
# General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with actition-remote-script. If not, see <https://www.gnu.org/licenses/>.

import Live
from _Framework.ControlSurface import ControlSurface
from _Framework.ButtonElement import ButtonElement
from _Framework.EncoderElement import EncoderElement
from _Framework.InputControlElement import MIDI_CC_TYPE

class Actition(ControlSurface):
    # indexed at 0
    MIDI_CHANNEL = 1
    DEVICE_NAME = "Actition"

    BUTTON1_CC = 20
    BUTTON1_MOMENTARY = False
    BUTTON2_CC = 21
    BUTTON2_MOMENTARY = False
    BUTTON3_CC = 22
    BUTTON3_MOMENTARY = False
    BUTTON4_CC = 23
    BUTTON4_MOMENTARY = True
    BUTTON5_CC = 24
    BUTTON5_MOMENTARY = False
    BUTTON6_CC = 25
    BUTTON6_MOMENTARY = False
    BUTTON7_CC = 26
    BUTTON7_MOMENTARY = False
    BUTTON8_CC = 27
    BUTTON8_MOMENTARY = True
    EXP_PEDAL_CC = 14

    def __init__(self, c_instance):
        super().__init__(c_instance)
        self.bindings = []

        with self.component_guard():
            self.create_controls()
            self.create_bindings()
        self.log_message("{}: setup complete".format(Actition.DEVICE_NAME))

    def create_controls(self):
        button_1 = ButtonElement(Actition.BUTTON1_MOMENTARY, MIDI_CC_TYPE, Actition.MIDI_CHANNEL, Actition.BUTTON1_CC)
        button_2 = ButtonElement(Actition.BUTTON2_MOMENTARY, MIDI_CC_TYPE, Actition.MIDI_CHANNEL, Actition.BUTTON2_CC)
        button_3 = ButtonElement(Actition.BUTTON3_MOMENTARY, MIDI_CC_TYPE, Actition.MIDI_CHANNEL, Actition.BUTTON3_CC)
        button_4 = ButtonElement(Actition.BUTTON4_MOMENTARY, MIDI_CC_TYPE, Actition.MIDI_CHANNEL, Actition.BUTTON4_CC)
        button_5 = ButtonElement(Actition.BUTTON5_MOMENTARY, MIDI_CC_TYPE, Actition.MIDI_CHANNEL, Actition.BUTTON5_CC)
        button_6 = ButtonElement(Actition.BUTTON6_MOMENTARY, MIDI_CC_TYPE, Actition.MIDI_CHANNEL, Actition.BUTTON6_CC)
        button_7 = ButtonElement(Actition.BUTTON7_MOMENTARY, MIDI_CC_TYPE, Actition.MIDI_CHANNEL, Actition.BUTTON7_CC)
        button_8 = ButtonElement(Actition.BUTTON8_MOMENTARY, MIDI_CC_TYPE, Actition.MIDI_CHANNEL, Actition.BUTTON8_CC)
        exp_pedal = EncoderElement(MIDI_CC_TYPE, Actition.MIDI_CHANNEL, Actition.EXP_PEDAL_CC, Live.MidiMap.MapMode.absolute)

        # using an audio effect device's macros we can visually represent
        # the actition controller. it uses 8 buttons, therefore 8 macros.
        # an expression pedal next to the controller, can also be
        # represented by a macro. ableton live can only add macros in pairs,
        # so there's one unused macro (above the expression pedal)
        self.actition_controller_layout = [
            button_5, button_6, button_7, button_8, None,
            button_1, button_2, button_3, button_4, exp_pedal
            ]

    def create_bindings(self):
        for index, element in enumerate(self.actition_controller_layout):
            # parameter 0 is always a device's on/off button; macros are 1-16
            # add 1 to the index to account for this
            callback = self.make_callback(index + 1)
            if element:
                element.add_value_listener(callback)
                self.bindings.append((element, callback))

    def make_callback(self, index):
        def callback(value):
            self.on_midi_received(index, value)
        return callback

    def find_device(self):
        track = self.song().view.selected_track
        for device in track.devices:
            if device.name == Actition.DEVICE_NAME and device.class_name == "AudioEffectGroupDevice":
                return device
        return None

    def on_midi_received(self, index, value):
        actition_device = self.find_device()
        if not actition_device:
            return

        parameters = actition_device.parameters
        parameter = parameters[index]
        if not parameter.is_enabled:
            return

        # expression pedal
        if index == 10:
            normalized_value = value / 127.0
            parameter.value = (parameter.min + normalized_value * (parameter.max - parameter.min))
        # buttons
        else:
            parameter.value = parameter.max if value > 0 else parameter.min

    def disconnect(self):
        for element, callback in self.bindings:
            element.remove_value_listener(callback)
        self.bindings = []
        super().disconnect()
