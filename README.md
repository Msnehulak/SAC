# SAutoControl 
(Snehulak Auto Control / SAC)

SAutoControl is a library made for bots and automations 

# Warning
- Now is only working on Linux!
- Only work on FHD (1920x1080px)
- Under development

## Commands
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
