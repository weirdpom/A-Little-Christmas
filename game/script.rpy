define m = Character("Mom")
define l = Character("Liam")
# n is narrator
define n = Character(
    "",
    what_slow_cps=15,
    what_color="#FFD800"
    )

label start:

    stop music fadeout 5.0

    play music "audio/Week 26 - Seaside CORAL REEF.ogg" fadein 5.0 volume 0.7

    n "Pain."

    n "You feel it."

    n "Your head is bursting with it."

    n "You twist and turn but nothing changes."

    n "Your head only grows hotter as you turn towards the hospital window."

    n "Looks like you'll have to stay here for the day."

    stop music fadeout 5.0

    scene window

    play music "alba_mac-gift-433342.mp3" loop

    n "Winter offers no remorse."

    n "Its snow mocks you, as you suffer from heat."

    n "Your cheeks burn, yet your fingers remain strangely cold."

    n "You pull the blanket closer, hoping to escape the strange chill running through your body."

    n "But it does little to help."

    n "One moment, you feel as though you're burning alive."

    n "The next, your entire body shivers uncontrollably."

    n "You close your eyes, desperately wishing the pain would disappear."

    n "But sleep offers no comfort."

    n "Even with your eyes shut, the pounding in your head refuses to fade."

    n "Suddenly, you feel a warm hand on your head."

    scene mom

    n ""

    return
