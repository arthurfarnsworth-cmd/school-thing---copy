input.onButtonPressed(Button.AB, function () {
    basic.showString("wednesday")
    wednesday()
})
function tuseday () {
    basic.showString("maths book")
    basic.showString("humatities book")
    basic.showString("science book")
}
input.onButtonPressed(Button.A, function () {
    music.play(music.stringPlayable("C A F - F A C - ", 60), music.PlaybackMode.UntilDone)
    music.play(music.stringPlayable("C F A C5 A G F - ", 60), music.PlaybackMode.UntilDone)
    music.play(music.stringPlayable("C A F - F A C - ", 60), music.PlaybackMode.UntilDone)
    music.play(music.stringPlayable("C F A C5 A G F - ", 60), music.PlaybackMode.UntilDone)
    music.play(music.stringPlayable("C C A G F E F G ", 122), music.PlaybackMode.UntilDone)
    music.play(music.stringPlayable("C5 C5 C5 B A G - - ", 500), music.PlaybackMode.UntilDone)
})
input.onButtonPressed(Button.B, function () {
    basic.showString("tuseday")
    tuseday()
})
function wednesday () {
    basic.showString("folder")
    basic.showString("english book")
    basic.showString("maths book")
}
input.onButtonPressed(Button.A, function () {
    basic.showString("monday")
    monday()
})
function monday () {
    basic.showString("PE kit")
    basic.showString("science book")
    basic.showString("english book")
}
input.onGesture(Gesture.TiltRight, function () {
    basic.showString("thursday")
    thursday()
})
function friday () {
    basic.showString("math book")
    basic.showString("pe kit")
    basic.showString("english book")
}
function thursday () {
    basic.showString("math book")
    basic.showString("pe kit")
    basic.showString("folder")
}
input.onGesture(Gesture.TiltLeft, function () {
    basic.showString("wednesday")
    friday()
})
