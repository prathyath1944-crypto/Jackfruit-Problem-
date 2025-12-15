import wx


def generate_magic_square(n):
    magic_square = [[0] * n for _ in range(n)]

    i = 0
    j = n // 2

    for num in range(1, n * n + 1):
        magic_square[i][j] = num

        new_i = (i - 1) % n
        new_j = (j + 1) % n

        if magic_square[new_i][new_j] != 0:
            i = (i + 1) % n
        else:
            i = new_i
            j = new_j

    return magic_square


class MagicSquareFrame(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Magic Square Generator", size=(400, 400))

        panel = wx.Panel(self)
        main_sizer = wx.BoxSizer(wx.VERTICAL)

        # Title
        title = wx.StaticText(panel, label="Magic Square Generator")
        title.SetFont(wx.Font(14, wx.FONTFAMILY_DEFAULT,
                              wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        main_sizer.Add(title, 0, wx.ALIGN_CENTER | wx.ALL, 10)

        # Input
        input_sizer = wx.BoxSizer(wx.HORIZONTAL)
        input_label = wx.StaticText(panel, label="Enter odd number:")
        self.input_box = wx.TextCtrl(panel, size=(80, -1))

        input_sizer.Add(input_label, 0, wx.ALL | wx.CENTER, 5)
        input_sizer.Add(self.input_box, 0, wx.ALL, 5)
        main_sizer.Add(input_sizer, 0, wx.ALIGN_CENTER)

        # Button
        btn = wx.Button(panel, label="Generate")
        btn.Bind(wx.EVT_BUTTON, self.on_generate)
        main_sizer.Add(btn, 0, wx.ALIGN_CENTER | wx.ALL, 10)

        # Output grid panel
        self.grid_panel = wx.Panel(panel)
        self.grid_sizer = wx.GridSizer(1, 1, 5, 5)
        self.grid_panel.SetSizer(self.grid_sizer)

        main_sizer.Add(self.grid_panel, 1, wx.EXPAND | wx.ALL, 10)

        panel.SetSizer(main_sizer)
        self.Centre()
        self.Show()

    def on_generate(self, event):
        try:
            n = int(self.input_box.GetValue())

            if n % 2 == 0:
                wx.MessageBox("Please enter an odd number!",
                              "Error", wx.OK | wx.ICON_ERROR)
                return

            square = generate_magic_square(n)

            # Clear previous grid
            self.grid_sizer.Clear(True)

            self.grid_sizer.SetRows(n)
            self.grid_sizer.SetCols(n)

            # Display square
            for i in range(n):
                for j in range(n):
                    label = wx.StaticText(
                        self.grid_panel,
                        label=str(square[i][j]),
                        style=wx.ALIGN_CENTER
                    )
                    label.SetFont(wx.Font(11, wx.FONTFAMILY_DEFAULT,
                                          wx.FONTSTYLE_NORMAL,
                                          wx.FONTWEIGHT_BOLD))
                    self.grid_sizer.Add(label, 0, wx.EXPAND | wx.ALL, 5)

            self.grid_panel.Layout()

        except ValueError:
            wx.MessageBox("Please enter a valid number!",
                          "Error", wx.OK | wx.ICON_ERROR)


# -------- Run App --------
app = wx.App()
MagicSquareFrame()
app.MainLoop()
