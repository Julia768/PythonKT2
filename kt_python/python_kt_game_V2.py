import module

for x in range(module.get_len_words()):
    module.start()
    while module.is_alive():
        module.get_info('Назовите букву или слово целиком: ')
        if module.won():
            if module.ugadal():
                module.show_message('Вы выиграли! Приз в студию')
                break
            else:
                module.add_known()
        else:
            module.damage()
        module.print_answer()
    else:
        module.show_message('Вы проиграли')
    if module.continue_ok():
        if module.want_continue():
            break
