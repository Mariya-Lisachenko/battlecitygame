«Battlecity»
Версия 1.0

Автор: Лисаченко Мария

Описание
Реализация компьютерной игры Battlecity - танчиков.

Требования
Python версии не ниже 3.6
PyGames, pyganim

Состав
Графическая версия: battlecity.py
Изображения: /assets
Музыка: /music
Схемы уровней: levels.xslx
Тесты: tests.py

Справка по запуску: [python battlecity.py --help | python battlecity.py --h | python battlecity.py -h]

Пример запуска: python battlecity.py 

Управление
Для начала работы приложения необходимо ввести в консоль python battlecity.py 

Уничтожайте вражеские танки, перемещаясь по полю с помощью клавиш WASD или стрелочек и стреляя по нажатию пробела. Не дайте врагам уничтожить вас или ваш штаб (орла). Поднимайте бонусы, чтобы усиливать свой танк. Нажмите Esc, чтобы поставить игру на паузу.

Подробности реализации

В игре реализован графический интерфейс на основе PyGame. В основе всего лежит класс Init, отвечающий за инициализацию новой игры и музыки, метод main, реализующий реализующий хранение и изменение состояния игрового поля и модули levels, levels-description, field_maker, задающие имеющиеся уровни. Модули bonus, bullets, enemy_maker, explosions_maker, tank и walls реализуют основные сущности игры - танки, бонусы, пули, препятствия и взрывы. Модули bullet_drawing, dpawing, explosion, tank_drawing и walls_drawing реализуют отрисовку элементов игры. 

На модули написаны тесты, покрытие по строкам - примерно 92%

Name                  Stmts   Miss  Cover
-----------------------------------------
bullet_drawing.py        27      0   100%
bullets.py               42      0   100%
enemy_maker.py           58      8    86%
explosion.py             28      7    75%
explosions_maker.py      10      5    50%
field_maker.py           62      0   100%
init_all.py              13      0   100%
levels.py                48      0   100%
tank.py                 202     28    86%
tank_drawing.py          11      0   100%
tests.py                740     50    93%
walls.py                163      6    96%
walls_drawing.py         22      4    82%
-----------------------------------------
TOTAL                  1426    108    92%
