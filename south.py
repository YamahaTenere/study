a=1
b=2
def profit_calendar(start_date, end_date, period=None):
    print(f"даты: {start_date} -> {end_date}\n")
    # period_dct = {'day': 'D', 'week': 'W-MON', 'month': 'MS', 'year': 'YE-DEC'}
    # date_range = pd.date_range(start=start_date, end=end_date, freq=period_dct[period])
    # start_date = pd.Timestamp(start_date[0])
    # end_date = pd.Timestamp(end_date[1])
    source_sheets_dfs = read_sheets(serie_archive_p)
    test_total = bet_total = 0
    for sheet_name, df in source_sheets_dfs.items():
        print()
        print_underlined(sheet_name)
        df['gameday'] = pd.to_datetime(df['gameday'], format='%Y-%m-%d')
        # фильтруем только первые строки дф игры
        df_unique_lines = df[df['player'].notna()]
        # Задаём диапазон дат
        date_filt_df = df_unique_lines[df_unique_lines['gameday'].between(start_date, end_date)]

        test_df = date_filt_df[(date_filt_df['test'].notna())]
        bet_df = date_filt_df[(date_filt_df['bet'].notna())]
        # Выбираем строки по этим индексам, столбец 'bet' и суммируем
        test_sum = test_df['res'].values.sum()
        bet_sum = bet_df['res'].values.sum()
        print(f'test: {colored_val(test_sum, 2)} || bet: {colored_val(bet_sum, 2)}')
        test_total += test_sum
        bet_total += bet_sum
    print()
    print('*' * 30)
    print(f'test: {colored_val(test_total, 2)} || bet: {colored_val(bet_total, 2)}')
    print('*' * 30)
print(a)
