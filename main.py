def on_a_pressed():
    if boneco.is_hitting_tile(CollisionDirection.BOTTOM):
        boneco.vy = -180
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_on_overlap(sprite, otherSprite):
    info.change_score_by(1)
    # A comida agora nasce em uma posição segura dentro da tela inicial
    otherSprite.set_position(randint(10, 150), randint(10, 110))
sprites.on_overlap(SpriteKind.player, SpriteKind.food, on_on_overlap)

comida: Sprite = None
boneco: Sprite = None

scene.set_background_image(assets.image("""
    cenario
    """))
tiles.set_current_tilemap(tilemap("""
    level1
    """))

# cria personagem
boneco = sprites.create(assets.image("""
    personagem
    """), SpriteKind.player)
boneco.set_position(20, 100)

# movimento
controller.move_sprite(boneco, 100, 0)

# gravidade
boneco.ay = 350

# câmera segue
scene.camera_follow_sprite(boneco)

# cria comida
comida = sprites.create(assets.image("""
    comida
    """), SpriteKind.food)
comida.set_position(120, 80)