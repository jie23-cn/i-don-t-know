
#导入ursina
from ursina import *
#导入第一人称
from ursina.prefabs.first_person_controller import FirstPersonController
#创建app
app = Ursina()
#导入素材
grass_texture=load_texture('assets/grass_block.png')
stone_texture=load_texture('assets/stone_block.png')
brick_texture=load_texture('assets/brick_block.png')
dirt_texture=load_texture('assets/dirt_block.png')
sky_texture=load_texture('assets/skybox.png')
arm_texture=load_texture('assets/arm_texture.png')
block_pick=1
#up区
def update():
    global block_pick
    if held_keys['1']:block_pick=1
    if held_keys['2']:block_pick=2
    if held_keys['3']:block_pick=3
    if held_keys['4']:block_pick=4

    if held_keys['left mouse'] or held_keys['right mouse']:
        hand.active()
    else:
        hand.passive()
#创建方块（按钮）
class Block(Button):
    def __init__(self,position=(0,0,0),texture = grass_texture):
        super().__init__(
            parent=scene,
            position = position,
            model='assets/block',
            origin_y=0.5,
            texture=texture,
            color = color.white,
            highlight_color=color.gray,
            scale = 0.5
        )
    
    def input(self,key):
        if self.hovered:
            if key == 'left mouse down':
                if block_pick==1:block = Block(position=self.position+mouse.normal,texture=grass_texture)
                if block_pick==2:block = Block(position=self.position+mouse.normal,texture=stone_texture)
                if block_pick==3:block = Block(position=self.position+mouse.normal,texture=brick_texture)
                if block_pick==4:block = Block(position=self.position+mouse.normal,texture=dirt_texture)
            if key == 'right mouse down':
                destroy(self)
#sky
class Sky(Entity):
    def __init__(self):
        super().__init__(
            parent=scene,
            model='sphere',
            texture=sky_texture,
            scale = 1000,
            double_sided = True
        )

#hand
class Hand(Entity):
    def __init__(self):
        super().__init__(
            parent=camera.ui,
            model='assets/arm',
            texture=arm_texture,
            scale = 0.2,
            rotation = Vec3(150,-10,0),
            position = Vec2(0.8,-0.6)
        )
    
    def active(self):
        self.position = Vec2(0.7,-0.4)
    
    def passive(self):
        self.position = Vec2(0.8,-0.6)


#生成地形
for z in range(1):
    for x in range(1):
        for y in range(100):
            block = Block(position=(x,y,z))


#HENCHENG
player = FirstPersonController()
sky = Sky()
hand=Hand()

app.run()