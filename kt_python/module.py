import random
f = open('words__descriptions.txt', encoding='utf-8')
answers = eval(f.readline())
descriptions = eval(f.readline())
lives = 0
known = ''
answer = ''
r_word = 0
def get_info(message=''):
    global current_word
    current_word = ''
    while True:
        current_word = input(message).strip().lower()
        if current_word != '':
            return current_word
        else:
            show_message('Введите что-нибудь')
def show_message(msg, end='\n'): print(msg, end=end)
def is_alive():
    global lives
    return lives > 0
def damage():
    global lives
    lives -= 1
    show_message('Неправильно. Вы теряете одну жизнь')
def summ(a, b):
    a += b
    return a
def get_len_words(): return len(answers)
def add_known():
    global known, current_word
    known = summ(known, current_word)
def to_str(int_a): return str(int_a)

def show_picture():
    f = open(summ(to_str(lives),'.txt'))
    while True:
        line = f.readline()
        if len(line) == 0:
            break
        print(line, end='')
    show_message('')

    
def print_answer():
    k = ''
    for x in range(len(answer)):
        if answer[x] in known:
            k = summ(k, answer[x])
        else:
            k = summ(k, '*')
    show_message(k)
    show_picture()
    
def won():
    if (len(current_word) == 1 and current_word in answer) or current_word == answer:
        return True
    else:
        return False
def ugadal():
    return (current_word.upper() == answer.upper() or (set(known+current_word)==set(answer)))

def want_continue():return (get_info('Вы хотите продолжить? да/нет ').lower() == 'нет')

def update_word():
    global lives, answer, r_word, known, descriptions,description
    lives, known = 3, ''
    r_word = random.randint(0, len(descriptions) - 1)
    answer = (answers.pop(r_word)).lower()
    description = descriptions.pop(r_word)

def continue_ok():
    return len(descriptions) > 0

def start():
    global r_word
    update_word()
    print_answer()
    show_message(description)
