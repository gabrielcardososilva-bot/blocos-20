controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    if (boneco.isHittingTile(CollisionDirection.Bottom)) {
        boneco.vy = -180
    }
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.Food, function (sprite, otherSprite) {
    info.changeScoreBy(1)
    // A comida agora nasce em uma posição segura dentro da tela inicial
    otherSprite.setPosition(randint(10, 150), randint(10, 110))
})
let boneco: Sprite = null
scene.setBackgroundImage(assets.image`cenario`)
tiles.setCurrentTilemap(tilemap`level1`)
// cria personagem
boneco = sprites.create(assets.image`personagem`, SpriteKind.Player)
boneco.setPosition(20, 100)
// movimento
controller.moveSprite(boneco, 100, 0)
// gravidade
boneco.ay = 350
// câmera segue
scene.cameraFollowSprite(boneco)
// cria comida
let comida = sprites.create(assets.image`comida`, SpriteKind.Food)
comida.setPosition(120, 80)
comida.setPosition(42, 116)
