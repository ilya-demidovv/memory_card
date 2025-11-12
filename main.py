from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QRadioButton, QPushButton, QGroupBox, QVBoxLayout, QHBoxLayout
from PyQt5.QtGui import QFont
from data import questions
from random import shuffle

shuffle(questions)
BANK = iter(questions)
SCORE = 0
AMOUNT = len(questions)

def start():
    ans_button.setText('Ответить')
    ans_button.clicked.disconnect(start)
    ans_button.clicked.connect(check_answer)
    get_question()
    RadioGroup_box.show()
    question_label.show()


def get_question() -> str:
    try:
        question, answers = next(BANK).values()
        set_question(question)
        set_answers(answers)
    except StopIteration:
        show_result()
        print('End of questions!')
    
def set_question(question_text:str) -> None:
    question_label.setText(question_text)

def set_answers(answers:list) -> None:
    global _
    _ = [rbn_1, rbn_2, rbn_3, rbn_4]
    shuffle(_)
    for btn, ans in zip(_, answers):
        btn.setText(ans)

def check_answer():
    global SCORE
    if _[0].isChecked():
        SCORE += 1
    get_question()

def show_result():
    question_label.setText('Результаты :)')
    ans_button.hide()
    RadioGroup_box.hide()
    Results.setText(
    f'''
    Количетво правильных: {SCORE}
    Количетво неправильных: {AMOUNT - SCORE}
    Процент ответов: {(SCORE/AMOUNT)*100}%
    ''')
    ResultGroup_box.show()


app = QApplication([])
main_window = QWidget()

#main window config
main_window.resize(1000, 500)
main_window.setWindowTitle('Memory Card')
Font = QFont('arial', 14)
main_window.setFont(Font)

#set main layouts
main_layout = QVBoxLayout()
layout_H1 = QHBoxLayout()
layout_H2 = QHBoxLayout()
layout_H3 = QHBoxLayout()

question_label = QLabel() #set question
layout_H1.addWidget(question_label, alignment=(Qt.AlignHCenter | Qt.AlignVCenter))


ResultGroup_box = QGroupBox() #set result group
layout_H2.addWidget(ResultGroup_box)
Result_line = QVBoxLayout()
Results = QLabel()
Result_line.addWidget(Results, alignment=Qt.AlignLeft)
ResultGroup_box.setLayout(Result_line)
ResultGroup_box.hide()


RadioGroup_box = QGroupBox() #set answers group
layout_H2.addWidget(RadioGroup_box)
rbn_1 = QRadioButton()
rbn_2 = QRadioButton()
rbn_3 = QRadioButton()
rbn_4 = QRadioButton()


Group_lineV1 = QVBoxLayout() #set gruop layouts
Group_lineH1 = QHBoxLayout()
Group_lineH1.addWidget(rbn_1, alignment=Qt.AlignLeft)
Group_lineH1.addWidget(rbn_2, alignment=Qt.AlignLeft)
Group_lineH2 = QHBoxLayout()
Group_lineH2.addWidget(rbn_3, alignment=Qt.AlignLeft)
Group_lineH2.addWidget(rbn_4, alignment=Qt.AlignLeft)
Group_lineV1.addLayout(Group_lineH1)
Group_lineV1.addLayout(Group_lineH2)
RadioGroup_box.setLayout(Group_lineV1)
RadioGroup_box.hide()


ans_button = QPushButton('Начать!') #set answer button
layout_H3.addStretch(1)
layout_H3.addWidget(ans_button, stretch=3)
layout_H3.addStretch(1)



main_layout.addLayout(layout_H1, stretch=2)
main_layout.addLayout(layout_H2, stretch=8)
main_layout.addStretch(1)
main_layout.addLayout(layout_H3, stretch=1)
main_layout.addStretch(1)
main_layout.setSpacing(5)

main_window.setLayout(main_layout)

ans_button.clicked.connect(start)

if __name__ == '__main__':
    main_window.show()
    app.exec_()