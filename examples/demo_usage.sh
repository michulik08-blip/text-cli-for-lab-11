#!/bin/bash

> data/app.log

echo "Успешные выполнения программы:" >> data/app.log
echo "При режиме process:" >> data/app.log

python main.py -i data/input.txt
echo "" >> data/app.log

python main.py -i data/input.txt --replace Python C++
echo "" >> data/app.log

python main.py -i data/input.txt --min-length 4
echo "" >> data/app.log 

python main.py -i data/input.txt --prefix ">>> "
echo "" >> data/app.log

echo "При режиме analyze:" >> data/app.log

python main.py -i data/input.txt -m analyze
echo "" >> data/app.log

python main.py -i data/input.txt -m analyze --replace Python Java --prefix ">>> "
echo "" >> data/app.log

echo "При режиме stats:" >> data/app.log

python main.py -i data/input.txt -m stats
echo "" >> data/app.log

echo "Неуспешные выполнения команд" >> data/app.log

echo "Файл не существует" >> data/app.log

python main.py -i data/does_not_exist.txt
echo "" >> data/app.log

echo "Вместо файла папка" >> data/app.log

python main.py -i data
echo "" >> data/app.log

echo "Неподходящая кодировка входного файла" >> data/app.log

printf '\377' > data/invalid_utf8.txt
python main.py -i data/invalid_utf8.txt
echo "" >> data/app.log

echo "Ошибка при сохранении результата" >> data/app.log

python main.py -i data/input.txt -o data