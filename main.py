from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QMessageBox,QHBoxLayout, QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QGroupBox, QRadioButton, QButtonGroup
from random import shuffle, randint


class Question():
    def __init__(self, question1, right_answer, wrong1, wrong2, wrong3):
        self.question = question1
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3


app = QApplication([])
main = QWidget()
main.setWindowTitle('Memory Card')
main.resize(400, 300)
grades = 0
count = 0

def next_question():
    global grades
    global count

    if count == len(questions_list):
        msg = QMessageBox()
        msg.setWindowTitle('Результат')
        msg.setText(f'Статистика\n Всего вопросов: {len(questions_list)}\n Правильных ответов: {grades}\n Статистика: {round((grades/len(questions_list)) * 100)}%')
        msg.exec_()
        
        print('Статистика')
        print('Всего вопросов:', len(questions_list))
        print('Правильных ответов:', grades)
        print('Статистика:', (grades/len(questions_list)) * 100, '%')
        
        count = 0
        grades = 0
        shuffle(questions_list)

    ask(questions_list[count])
    count += 1
    

def show_result():
    radioGroupBox.hide()
    ansGroupBox.show()
    answer.setText('Следующий вопрос')

def show_question():
    ansGroupBox.hide()
    radioGroupBox.show()
    answer.setText('Ответить')
    radioGroup.setExclusive(False)
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    radioGroup.setExclusive(True)

def click_OK():
    if answer.text() == 'Ответить':
        check_answer()
    elif answer.text() == 'Следующий вопрос':
        next_question()

def start_test():
    if answer.text() == 'Ответить':
        show_result()
    elif answer.text() == 'Следующий вопрос':
        show_question()

def ask(q: Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    qestion.setText(q.question)
    ans.setText(q.right_answer)
    show_question()

def check_answer():
    global grades
    if answers[0].isChecked():
        show_correct('Правильно')
        grades += 1

    else:
        show_correct('Неправильно')
    

def show_correct(result):
    text.setText(result)
    show_result()



main_line = QVBoxLayout()
qestion = QLabel('Какой национальности не существует?')
h1Line = QHBoxLayout()
b2Line = QGroupBox('Варианты')
h3Line = QHBoxLayout()

answer = QPushButton('Ответить')

radioGroupBox = QGroupBox("Варианты ответов")
rbtn_1 = QRadioButton('Энцы')
rbtn_2 = QRadioButton('Смурфы')
rbtn_3 = QRadioButton('Чулымцы')
rbtn_4 = QRadioButton('Алеуты')
answers = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]

layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()

layout_ans2.addWidget(rbtn_1)
layout_ans2.addWidget(rbtn_2)
layout_ans3.addWidget(rbtn_3)
layout_ans3.addWidget(rbtn_4)
layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)

radioGroupBox.setLayout(layout_ans1)



ansGroupBox = QGroupBox('Результат теста')
ansGroupBox.hide()
text = QLabel('Правильно/Неправильно')
ans = QLabel('Правильный ответ')

layout_ans = QVBoxLayout()
layout_ans.addWidget(text)
layout_ans.addWidget(ans, alignment=Qt.AlignCenter)

ansGroupBox.setLayout(layout_ans)


main_line.addWidget(qestion, alignment=Qt.AlignCenter)
h3Line.addStretch(1)
h3Line.addWidget(answer, stretch=3)
h3Line.addStretch(1)
main_line.addWidget(radioGroupBox)
main_line.addWidget(ansGroupBox)

radioGroup = QButtonGroup()
radioGroup.addButton(rbtn_1)
radioGroup.addButton(rbtn_2)
radioGroup.addButton(rbtn_3)
radioGroup.addButton(rbtn_4)

main_line.addLayout(h1Line)
main_line.addLayout(h3Line)

questions_list = []
questions_list.append(Question('Какая самая большая планета в Солнечной системе?', 'Юпитер', 'Сатурн', 'Земля', 'Нептун'))
questions_list.append(Question('Какая страна из перечисленных находится в Европе?', 'Италия', 'Таиланд', 'Мексика', 'Египет'))
questions_list.append(Question('Какой океан самый большой по площади?', 'Тихий', 'Антлантический', 'Северо-Ледовитый', 'Индийский'))
questions_list.append(Question('Столицей какой страны являтется город Анкара?', 'Турция', 'Греция', 'Новая зеландия', 'Австралия'))
questions_list.append(Question('Как часто проводятся летние олимпийские игры?', 'Раз в 4 года', 'Каждый год', 'Раз в 5 лет', 'Раз в 2 года'))
next_question()
answer.clicked.connect(click_OK)
main.setLayout(main_line)
main.show()
app.exec_()
