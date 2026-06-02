# SAutoControl 
(Snehulak Auto Control / SAC)

SAutoControl is a library made for bots and automations 

---
# Warning
- Now is only working on Linux!
- Only work on FHD (1920x1080px)
- Under early development!

---
# Commands
`mouse` Low-level mouse contro

### Relative
`mouse.rel(x, y)` Move mouse by some amount
* `mouse.rel.left(px)` Move mouse relativeli to left
* `mouse.rel.right(px)` Move mouse relativeli right
* `mouse.rel.up(px)` Move mouse relativeli up
* `mouse.rel.down(px)` Move mouse relativeli down 


### Absolute
`mouse.abs(x, y)` Move mouse to X, Y


### Buttons
`mouse.btn.press(button)` Press a mouse button <br>
`mouse.btn.release(button)` Release a mouse button

#### Note
button is ['left', 'right']

---
# Idea
From `LinuxModule.py` and `WindowsModule.py` take basic commands to contro mouse and keyboard. 
Theas basic commands are going to be used to create more complex commands like: click to box, smooth move and more.

---
# Road Map
-[X] Load Screan size insted of lix FHD
-[ ] Add Windows support
-[ ] Add more complex commands
-[X] Add keyboard support
