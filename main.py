from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
from assets.source.word import *

app = Ursina()
window.fullscreen = True


def update_hotbar():

    global selected_block

    for i, slot in enumerate(hotbar):
        slot.color = color.azure if i == selected_block else color.rgba(100,100,100,180)

def update_held_block():

    held_block.texture = texture_game[selected_block]

def input(key):
    global selected_block
    global selected_block
    
    if key == 'right mouse down':
        hit_info = raycast(camera.world_position, camera.forward, distance=5)
        if hit_info.hit:
            Voxel(
    position=hit_info.entity.position + hit_info.normal,
    texture=texture_game[selected_block]
)
    if key == 'left mouse down' and mouse.hovered_entity:
        if mouse.hovered_entity.breakable:
            destroy(mouse.hovered_entity)

    if key in ['1', '2', '3', '4', '5', '6', '7', '8', '9']:
        selected_block = int(key) - 1
        update_hotbar()
    
    if key in ['1', '2', '3', '4', '5', '6', '7', '8', '9']:

        selected_block = int(key) - 1

        update_hotbar()
        update_held_block()

Sky()
FirstPersonController()
app.run()