import sys
import tkinter as tk


class Window:

    def __init__(self):
        self.window = None
    def open(self):
        self.window = tk.Tk()
        self.window.title("Native Windows Window")
        self.window.geometry("600x400")  # WidthxHeight


    def putBaseForm(self, labelsSourceFile):
        try:
            with open (labelsSourceFile) as lsf:
                fileContents = lsf.readlines()

                # Make a "table" with labels and text input boxes
                for row, line in enumerate(fileContents):
                    text = line.strip()

                    label = tk.Label(self.window, text=text)
                    label.grid(row=row, column=0, padx=5, pady=5, sticky="w")

                    entry = tk.Entry(self.window)
                    entry.grid(row=row, column=1, padx=5, pady=5)

        except FileNotFoundError:
            sys.stderr.write("Could not open file.\n")


        '''
        fileContentsAsSting: str = lsf.read()
                        print(fileContentsAsSting)
                        labelsTable = tk.Label(self.window, text=fileContentsAsSting)
                        newSize:int = labelsTable.size * 2
                        labelsTable.extend(newSize) # make the labels table double the cells, so each question can have a form assigned to it
                        for i in range(start=1, stop=newSize, step=2):
                            labelsTable[i] = TextInputBox()
                        labelsTable.pack(pady=20)
                except FileNotFoundError:
                    sys.stderr.write("Could not open file.")
        '''

        # Add a default button
        button = tk.Button(self.window, text="Close", command=self.window.destroy)
        button.grid(row=len(fileContents), column=0, columnspan=2, pady=10)

        # Start the window's main loop
        self.window.mainloop()



    def display(self, _Displayable):
        pass
