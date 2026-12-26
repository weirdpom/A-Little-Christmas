define m = Character("Mom")
define l = Character("Liam")
# n is narrator
define n = Character(
    "",
    what_slow_cps=15,
    what_color="#FFD800"
    )

init python:
    achievement.register("finished_game")

transform achievement_slide:
    on show:
        alpha 0.0 yoffset -40
        easeout 0.6 alpha 1.0 yoffset 0
    on hide:
        easein 0.6 alpha 0.0 yoffset -40

screen achievement_popup(title):
    zorder 200

    frame:
        at achievement_slide
        xalign 0.5
        ypos 60
        background Solid("#FFD800")
        padding (4, 4)

        frame:
            background Solid("#14213D")
            padding (40, 22)

            hbox:
                spacing 25

                text "★":
                    font "DejaVuSans.ttf"
                    size 64
                    color "#FFD800"
                    yalign 0.5

                vbox:
                    spacing 4
                    yalign 0.5

                    text "ACHIEVEMENT UNLOCKED":
                        size 20
                        color "#FFD800"
                    text title:
                        size 34
                        color "#FFFFFF"

    timer 4.0 action Hide("achievement_popup")

label start:

    stop music fadeout 5.0

    play music "audio/Week 26 - Seaside CORAL REEF.ogg" fadein 5.0 volume 0.7

    n "Pain."

    n "You feel it."

    n "Your head is bursting with it."

    n "You twist and turn, but nothing changes."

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

    m "It's going to be okay, sweetie."

    m "I know it's not easy on you, Liam."

    m "But I promise things will get better."

    l "Promise, Mom?"

    n "She smiles."

    m "I promise."

    n "Her thumb brushes the damp hair off your forehead."

    l "I didn't want to be here for Christmas."

    m "I know, baby."

    l "We didn't even get to put the star on the tree."

    m "It's still in the box. I'm not putting it up without you."

    l "Really?"

    m "Really. That's your job. I'd probably put it on crooked anyway."

    l "What's that?"

    m "What does it look like?"

    m "It's not much. No big dinner, no lights, no snowman."

    m "But I've got you, and you've got me."

    m "So I guess this year, we're just having a little Christmas."

    l "Mom... that was so cheesy."

    window hide
    stop music fadeout 3.0

    scene black
    with Dissolve(3.0)

    pause 1.0

    $ achievement.grant("finished_game")
    show screen achievement_popup("You finished the game!")
    $ renpy.pause(4.8, hard=True)

    return
