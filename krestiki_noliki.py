import tkinter as tk
from tkinter import simpledialog


# --- 1. Логика игры (Backend) ---
class TicTacToeGame:
    def __init__(self):
        self.current_player = "X"
        self.board = [""] * 9
        self.winning_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Горизонталь
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Вертикаль
            [0, 4, 8], [2, 4, 6]  # Диагонали
        ]

    def make_move(self, index):
        """Обработка хода игрока. Возвращает True, если ход успешен."""
        if self.board[index] == "" and self.check_winner() is None:
            self.board[index] = self.current_player
            self.current_player = "O" if self.current_player == "X" else "X"
            return True
        return False

    def check_winner(self):
        """
        Проверяет, есть ли победитель.
        Возвращает индекс победившей комбинации (например, [0,1,2]) или None.
        """
        for combo in self.winning_combinations:
            a, b, c = combo
            if self.board[a] == self.board[b] == self.board[c] != "":
                return combo  # Возвращаем саму комбинацию
        return None

    def is_board_full(self):
        """Проверяет, заполнена ли доска (ничья)."""
        return "" not in self.board

    def reset(self):
        """Сброс игры к начальному состоянию."""
        self.current_player = "X"
        self.board = [""] * 9


# --- 2. Графический интерфейс (Frontend) ---
class TicTacToeApp:
    def __init__(self, root):
        self.game = TicTacToeGame()
        self.root = root
        self.root.title("Крестики-Нолики")

        # Запрашиваем имена игроков при запуске
        self.player_names = self.get_player_names()
        if not self.player_names:  # Если нажали "Отмена", закрываем приложение
            root.destroy()
            return

        # Словарь для связи символа (X/O) с именем игрока
        self.symbol_to_player = {"X": self.player_names[0], "O": self.player_names[1]}

        # Настройка стиля кнопок
        self.button_style = {
            "font": ('Arial', 40),
            "width": 3,
            "height": 1
        }

        self.frame = tk.Frame(self.root)
        self.frame.pack()

        self.buttons = []
        for i in range(9):
            btn = tk.Button(self.frame, **self.button_style,
                            command=lambda i=i: self.on_button_click(i))
            btn.grid(row=i // 3, column=i % 3, padx=5, pady=5)
            self.buttons.append(btn)

        self.reset_btn = tk.Button(self.root, text="Новая игра", font=('Arial', 16), command=self.reset_game)
        self.reset_btn.pack(pady=10)

    def get_player_names(self):
        """Выводит диалоговые окна для ввода имен."""
        name1 = simpledialog.askstring("Игрок 1", "Введите имя для крестиков (X):", parent=self.root)
        if name1 is None:  # Пользователь нажал "Отмена"
            return None

        name2 = simpledialog.askstring("Игрок 2", "Введите имя для ноликов (O):", parent=self.root)
        if name2 is None:
            return None

        return (name1, name2)

    def on_button_click(self, index):
        """Обработчик нажатия на кнопку в сетке."""
        if self.game.make_move(index):
            # Обновляем текст на кнопке
            self.buttons[index].config(text=self.game.board[index])

            winner_combo = self.game.check_winner()
            if winner_combo:
                # Находим символ победителя из первой клетки победившей комбинации
                winner_symbol = self.game.board[winner_combo[0]]
                winner_name = self.symbol_to_player[winner_symbol]
                tk.messagebox.showinfo("Конец игры", f"Победил {winner_name}!")
                self.reset_game()
            elif self.game.is_board_full():
                tk.messagebox.showinfo("Конец игры", "Ничья!")
                self.reset_game()

    def reset_game(self):
        """Сброс игры и повторный запрос имен."""
        self.game.reset()
        for btn in self.buttons:
            btn.config(text="")

        # Сброс имен игроков перед новой партией
        new_names = self.get_player_names()
        if new_names:  # Если игрок не нажал "Отмена"
            self.player_names = new_names
            self.symbol_to_player = {"X": new_names[0], "O": new_names[1]}


# --- Запуск приложения ---
if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeApp(root)
    root.mainloop()