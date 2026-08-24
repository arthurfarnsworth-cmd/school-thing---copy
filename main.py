def on_button_pressed_ab():
    basic.show_string("wednesday")
    wednesday()
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def tuseday():
    basic.show_string("maths book")
    basic.show_string("humatities book")
    basic.show_string("science book")

def on_button_pressed_a():
    music.play(music.string_playable("C A F - F A C - ", 60),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("C F A C5 A G F - ", 60),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("C A F - F A C - ", 60),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("C F A C5 A G F - ", 60),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("C C A G F E F G ", 122),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("C5 C5 C5 B A G - - ", 500),
        music.PlaybackMode.UNTIL_DONE)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_string("tuseday")
    tuseday()
input.on_button_pressed(Button.B, on_button_pressed_b)

def wednesday():
    basic.show_string("folder")
    basic.show_string("english book")
    basic.show_string("maths book")

def on_button_pressed_a2():
    basic.show_string("monday")
    monday()
input.on_button_pressed(Button.A, on_button_pressed_a2)

def monday():
    basic.show_string("PE kit")
    basic.show_string("science book")
    basic.show_string("english book")

def on_gesture_tilt_right():
    basic.show_string("thursday")
    thursday()
input.on_gesture(Gesture.TILT_RIGHT, on_gesture_tilt_right)

def friday():
    basic.show_string("math book")
    basic.show_string("pe kit")
    basic.show_string("english book")
def thursday():
    basic.show_string("math book")
    basic.show_string("pe kit")
    basic.show_string("folder")

def on_gesture_tilt_left():
    basic.show_string("wednesday")
    friday()
input.on_gesture(Gesture.TILT_LEFT, on_gesture_tilt_left)
