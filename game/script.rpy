define e = Character("Люся")
define p = Character("Проводник")
define s = Character("Снежок")
default score = 0

screen timeskip(text="Несколько часов спустя..."):
    add Solid("#000")
    
    text text:
        xalign 0.5
        yalign 0.5
        size 40
        color "#ffffff"

    key "dismiss" action Return()


label start:
    scene poezd with fade
    "Поезд едет по снежным лесам в горах."
    "За окном очень холодно, около -42 градусов."
    "Если поезд встанет, получится ли..."
    "{color=#f00}{size=+10}Приехать живым..?{/size}{/color}"
    scene poezd_vstal with fade
    
    
    scene poezd_vnutri_nosvet 

    show jenshina at left

    e "*Похоже, какие-то проблемы...*"

    show machinist at right with moveinright
    p "Пожалуйста, не беспокойтесь. Сейчас уточню информацию у машиниста"
    hide machinist at right with moveoutright

    show cuty_boy at right with moveinright
    "???" "Беспокоитесь?"
    "???" "Такое уже бывало..."
    e "Бывало?"
    "???" "Если ехать по снежным маршрутам, нужно быть готовым к сюрпризам от природы."
    "???" "Например, лось выбежит на рельсы... Простите, я заставляю Вас нервничать..."
    e "Всё в порядке. Как Вас зовут? Нам ещё долго вместе ехать"
    "???" "Меня зовут Снежок."
    e "Ваше имя похоже на имя кота..."
    show cuty_boy_smile at right with dissolve
    s "Да, думаю может быть похоже. Как Ваше имя?"
    e "Люся..."
    hide cuty_boy_smile with dissolve
    show cuty_boy at center with move
    show machinist at right with moveinright
    p "Машинист сообщает, что мы застряли на необределённый срок. Пожалуйста, сохраняйте спокойствие"
    p "Если Вы с таким сталкивались с такими ситуациями, мы готовы Вас выслушать..."
    s "До ближайшей остановки больше 10 км, пешком не дойти..."
    s "Нужно как-то согреться..."
    menu:
        "О чём спросить проводника?"

        "О количестве угля":
            $ score -= 1
            e "Сколько угля осталось в поезде?"
            jump sad_scene
    
        "О количестве людей":
            $ score += 1
            "Ты промолчала."
            jump norm_scene

label sad_scene:
    p "Угля осталось на 2 дня, если прогреть все вагоны"
    e "Если поезд не на ходу, то угля будет тратится меньше, так?"
    p "Возможно, думаю следует дождаться помощи от ближайшей деревни."
    hide machinist at right with moveoutright
    show cuty_boy at right with moveinright
    s "Я даже немного волнуюсь..."
    e "Нас не должны оставить."
    e "По крайней мере я надеюсь."
    s "А где хранится уголь?"
    e "Не знаю, должно быть там же, где печь или на улице."
    s "Может быть. Проводник выходил на улицу. Довольно опасно, в лесу есть медведи и волки..."
    e "В такой холод?!"
    s "Особенно в такой холод, они очень голодные!"
    e "От таких разговоров я сама проголодалась. Ты хочешь сходить поесть в вагон-ресторан?"
    s "Я не ем еду людей..."
    e "...Ну ладно. Всретимся позже!"
    hide jenshina with moveoutleft
    hide cuty_boy with moveoutright
    
    show screen timeskip("Несколько часов спустя...")
    pause 2.5
    hide screen timeskip

    show jenshina at left with moveinleft
    e "А где Снежок..."
    show machinist at right with moveinright
    e "Извините, не видели ли Вы молодого человека в шаке со светлыми волосами?"
    p "Я его не видел... Но дверь вагона была открыта. Я не придал значение...Быть может он вышел!?"
    e "Пожалуйста, откройте дверь, скорее!"
    hide jenshina with moveoutleft
    scene poezd_outside with fade

    show cuty_boy_snow at left
    show jenshina at right with moveinright
    e "Что ты здесь делаешь?! Тут больше 10 минут находится нельзя!!"
    e "Ты..."
    s "Так вот я и греюсь... Деврь закрыли."
    e "Чтобы согреться, не нужно есть уголь!"
    e "Мало того, что ты отравишься, так и у нас мало топлива. Мы же все не доживём..."
    return