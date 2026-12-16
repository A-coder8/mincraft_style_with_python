from ursina import *

texture_game = [
    load_texture('./assets/texture/blocks/grass.png'),
    load_texture('./assets/texture/blocks/dirt.png'),
    load_texture('./assets/texture/blocks/stone_1.png'),
    load_texture('./assets/texture/blocks/wood_1.png'),
    load_texture('./assets/texture/blocks/wood_2.png'),
    load_texture('./assets/texture/blocks/Brick.png'),
    load_texture('./assets/texture/blocks/stone_brick.png'),
    load_texture('./assets/texture/blocks/diamond_full.png'),
    load_texture('./assets/texture/blocks/gold_full.png'),
    load_texture('./assets/texture/blocks/diamond.png'),
    load_texture('./assets/texture/blocks/bedrock.png')
]

hotbar = []
hotbar_icons = []

ore_pos = [random.randint(10, 20), random.randint(1, 5), random.randint(0, 0), random.randint(10, 15)]
ore_pos2 = [random.randint(10, 20), random.randint(1, 5), random.randint(0, 0), random.randint(10, 15)]
selected_block = 0

for i in range(9):

    slot = Button(
        parent=camera.ui,
        model='quad',
        color=color.rgba(100, 100, 100, 180),
        scale=(0.075, 0.075),
        position=(-0.3 + i * 0.075, -0.43)
    )

    hotbar.append(slot)

    icon = Entity(
        parent=slot,
        model='quad',
        texture=texture_game[i % len(texture_game)],
        scale=(0.65, 0.65),
        z=-0.01
    )

    hotbar_icons.append(icon)

held_block = Entity(
    parent=camera,
    model='cube',
    texture=texture_game[0],
    scale=0.25,
    position=(0.6, -0.5, 1),
    rotation=(10, -20, 10)
)

class Voxel(Button):
    def __init__(self, position=(0,0,0),  texture='./assets/texture/blocks/grass.png', breakable=True):
        super().__init__(
            parent=scene,
            position=position,
            model='cube',
            origin_y=0.5,
            texture=texture,
            color=color.hsv(0, 0, random.uniform(0.9, 1.0)),
            highlight_color=color.lime,
            scale=1
        )
        self.breakable = breakable

for z in range(20):
    for x in range(20):
            voxel = Voxel(position=(x,0,z))
            voxel = Voxel(position=(x,-1,z),texture=texture_game[1])
            voxel = Voxel(position=(x,-2,z),texture=texture_game[1])
            voxel = Voxel(position=(x,-3,z),texture=texture_game[1])
            for i in range(-4, -7, -1):
                voxel = Voxel(position=(x,i,z),texture=texture_game[2])
            voxel = Voxel(position=(x,-7,z),texture=texture_game[-1], breakable=False)
            
for z in range(0, 10):          
    for x in range(0, 20):     
        voxel = Voxel(position=(x, 1, z), texture=texture_game[0])

for z in range(0, 5):          
    for x in range(0, 10):     
        voxel = Voxel(position=(x, 2, z), texture=texture_game[0])

for z in ore_pos:
    for x in ore_pos2:
        voxel = Voxel(position=(x, -5, z), texture=texture_game[-2])
        