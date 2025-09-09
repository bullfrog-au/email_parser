from logging import root
import tkinter as tk
from tkinter import ttk
import tk_scroll

class GUI_Application():
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Daily Summary Review")
        height = self.root.winfo_screenheight()-100
        self.root.geometry("%dx%d" % (1200, height))
        self.root.geometry(f"+0+0")
        self.root.resizable(True, True)

        self.label_colour = "dodgerblue2"
        
        

        #Define all of the entry and text variables
        self.date_var = tk.StringVar()
        self.platform_var = tk.StringVar()
        self.oim_var = tk.StringVar()
        self.today_method1_var = tk.StringVar()
        self.today_locations1_var = tk.StringVar()
        self.today_mwo1_var = tk.StringVar()
        self.today_technicians1_var = tk.StringVar()
        self.today_completion1_var = tk.StringVar()
        self.today_equipment1_var = tk.StringVar()
        self.today_method2_var = tk.StringVar()
        self.today_locations2_var = tk.StringVar()
        self.today_mwo2_var = tk.StringVar()
        self.today_technicians2_var = tk.StringVar()
        self.today_completion2_var = tk.StringVar()
        self.today_equipment2_var = tk.StringVar()
        self.today_method3_var = tk.StringVar()
        self.today_locations3_var = tk.StringVar()
        self.today_mwo3_var = tk.StringVar()
        self.today_technicians3_var = tk.StringVar()
        self.today_completion3_var = tk.StringVar()
        self.today_equipment3_var = tk.StringVar()
        self.today_method4_var = tk.StringVar()
        self.today_locations4_var = tk.StringVar()
        self.today_mwo4_var = tk.StringVar()
        self.today_technicians4_var = tk.StringVar()
        self.today_completion4_var = tk.StringVar()
        self.today_equipment4_var = tk.StringVar()
        self.today_method5_var = tk.StringVar()
        self.today_locations5_var = tk.StringVar()
        self.today_mwo5_var = tk.StringVar()
        self.today_technicians5_var = tk.StringVar()
        self.today_completion5_var = tk.StringVar()
        self.today_equipment5_var = tk.StringVar()
        self.delays_var = tk.StringVar()
        self.other_var = tk.StringVar()
        self.tomorrow_plan1_var = tk.StringVar()
        self.tomorrow_mwo1_var = tk.StringVar()
        self.tomorrow_technicians1_var = tk.StringVar()
        self.tomorrow_completion1_var = tk.StringVar()
        self.tomorrow_equipment1_var = tk.StringVar()
        self.tomorrow_plan2_var = tk.StringVar()
        self.tomorrow_mwo2_var = tk.StringVar()
        self.tomorrow_technicians2_var = tk.StringVar()
        self.tomorrow_completion2_var = tk.StringVar()
        self.tomorrow_equipment2_var = tk.StringVar()
        self.tomorrow_plan3_var = tk.StringVar()
        self.tomorrow_mwo3_var = tk.StringVar()
        self.tomorrow_technicians3_var = tk.StringVar()
        self.tomorrow_completion3_var = tk.StringVar()
        self.tomorrow_equipment3_var = tk.StringVar()
        self.tomorrow_plan4_var = tk.StringVar()
        self.tomorrow_mwo4_var = tk.StringVar()
        self.tomorrow_technicians4_var = tk.StringVar()
        self.tomorrow_completion4_var = tk.StringVar()
        self.tomorrow_equipment4_var = tk.StringVar()
        self.tomorrow_plan5_var = tk.StringVar()
        self.tomorrow_mwo5_var = tk.StringVar()
        self.tomorrow_technicians5_var = tk.StringVar()
        self.tomorrow_completion5_var = tk.StringVar()
        self.tomorrow_equipment5_var = tk.StringVar()
        self.access_requirements_var = tk.StringVar()
        self.equipment1_var = tk.StringVar()
        self.serial_number1_var = tk.StringVar()
        self.cal_due1_var = tk.StringVar()
        self.tag_due1_var = tk.StringVar()
        self.issues_comments1_var = tk.StringVar()
        self.equipment2_var = tk.StringVar()
        self.serial_number2_var = tk.StringVar()
        self.cal_due2_var = tk.StringVar()
        self.tag_due2_var = tk.StringVar()
        self.issues_comments2_var = tk.StringVar()
        self.equipment3_var = tk.StringVar()
        self.serial_number3_var = tk.StringVar()
        self.cal_due3_var = tk.StringVar()
        self.tag_due3_var = tk.StringVar()
        self.issues_comments3_var = tk.StringVar()
        self.equipment4_var = tk.StringVar()
        self.serial_number4_var = tk.StringVar()
        self.cal_due4_var = tk.StringVar()
        self.tag_due4_var = tk.StringVar()
        self.issues_comments4_var = tk.StringVar()
        self.equipment5_var = tk.StringVar()
        self.serial_number5_var = tk.StringVar()
        self.cal_due5_var = tk.StringVar()
        self.tag_due5_var = tk.StringVar()
        self.issues_comments5_var = tk.StringVar()
        self.equipment6_var = tk.StringVar()
        self.serial_number6_var = tk.StringVar()
        self.cal_due6_var = tk.StringVar()
        self.tag_due6_var = tk.StringVar()
        self.issues_comments6_var = tk.StringVar()
        self.equipment7_var = tk.StringVar()
        self.serial_number7_var = tk.StringVar()
        self.cal_due7_var = tk.StringVar()
        self.tag_due7_var = tk.StringVar()
        self.issues_comments7_var = tk.StringVar()
        self.equipment8_var = tk.StringVar()
        self.serial_number8_var = tk.StringVar()
        self.cal_due8_var = tk.StringVar()
        self.tag_due8_var = tk.StringVar()
        self.issues_comments8_var = tk.StringVar()
        self.equipment9_var = tk.StringVar()
        self.serial_number9_var = tk.StringVar()
        self.cal_due9_var = tk.StringVar()
        self.tag_due9_var = tk.StringVar()
        self.issues_comments9_var = tk.StringVar()
        self.equipment10_var = tk.StringVar()
        self.serial_number10_var = tk.StringVar()
        self.cal_due10_var = tk.StringVar()
        self.tag_due10_var = tk.StringVar()
        self.issues_comments10_var = tk.StringVar()
        self.equipment11_var = tk.StringVar()
        self.serial_number11_var = tk.StringVar()
        self.cal_due11_var = tk.StringVar()
        self.tag_due11_var = tk.StringVar()
        self.issues_comments11_var = tk.StringVar()
        self.equipment12_var = tk.StringVar()
        self.serial_number12_var = tk.StringVar()
        self.cal_due12_var = tk.StringVar()
        self.tag_due12_var = tk.StringVar()
        self.issues_comments12_var = tk.StringVar()
        self.equipment13_var = tk.StringVar()
        self.serial_number13_var = tk.StringVar()
        self.cal_due13_var = tk.StringVar()
        self.tag_due13_var = tk.StringVar()
        self.issues_comments13_var = tk.StringVar()
        self.equipment14_var = tk.StringVar()
        self.serial_number14_var = tk.StringVar()
        self.cal_due14_var = tk.StringVar()
        self.tag_due14_var = tk.StringVar()
        self.issues_comments14_var = tk.StringVar()
        self.gangbox_var = tk.StringVar()
        self.missing_var = tk.StringVar()
        self.required_var = tk.StringVar()

        self.__grid_setup()

    def run(self, initial_data: dict):
        self.populate(initial_data)
        self.root.mainloop()


    def __grid_setup(self):        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)
        self.root.rowconfigure(2, weight=1)
        self.root.rowconfigure(3, weight=1)
        self.root.rowconfigure(4, weight=1)
        self.root.rowconfigure(5, weight=1)
        self.root.rowconfigure(6, weight=1)
        self.root.rowconfigure(7, weight=1)

        self.__create_header_row()
        self.__create_today_row()
        self.__create_delays_row()
        self.__create_tomorrow_row()
        self.__create_access_row()
        self.__create_equipment_row()
        self.__create_gangbox_row()
        self.__create_required_row()
        self.__create_buttons_row()

    def __create_header_row(self):
        header_frame = tk.Frame(self.root, bd=2, relief=tk.RAISED, bg="lightgray", border=5)
        header_frame.grid(row=0, column=0, padx=1, pady=5, sticky="EW")

        label_date = ttk.Label(header_frame, text="Date", background=self.label_colour)
        label_platform = ttk.Label(header_frame, text="Platform", background=self.label_colour)
        label_oim = ttk.Label(header_frame, text="OIM", background=self.label_colour)

        entry_date = ttk.Entry(header_frame, textvariable=self.date_var)
        entry_platform = ttk.Entry(header_frame, textvariable=self.platform_var)
        entry_oim = ttk.Entry(header_frame, textvariable=self.oim_var)

        label_date.grid(row=0, column=0, padx=5, pady=5)
        label_platform.grid(row=0, column=2, padx=5, pady=5)
        label_oim.grid(row=0, column=4, padx=5, pady=5)

        entry_date.grid(row=0, column=1, padx=5, pady=5)
        entry_platform.grid(row=0, column=3, padx=5, pady=5)
        entry_oim.grid(row=0, column=5, padx=5, pady=5)

    def __create_today_row(self):
        self.today_frame = tk.Frame(self.root, bd=2, relief=tk.RAISED, bg="lightgray", border=5)
        self.today_frame.grid(row=1, column=0, padx=5, pady=5, sticky="NSEW")

        self.today_frame.columnconfigure(0, weight=1, minsize=110)
        self.today_frame.columnconfigure(1, weight=1, minsize=150)
        self.today_frame.columnconfigure(2, weight=1, minsize=150)
        self.today_frame.columnconfigure(3, weight=1, minsize=150)
        self.today_frame.columnconfigure(4, weight=1, minsize=150)
        self.today_frame.columnconfigure(5, weight=1, minsize=150)

        self.today_frame.rowconfigure(0, weight=1)
        self.today_frame.rowconfigure(1, weight=1)
        self.today_frame.rowconfigure(2, weight=1)
        self.today_frame.rowconfigure(3, weight=1)
        self.today_frame.rowconfigure(4, weight=1)
        self.today_frame.rowconfigure(5, weight=1)

        #Labels column (first column)
        #Method, Locations / Vesels, MWO, Technicians, % Completion, Equipment Used
        labels = ["Method", "Locations / Vessels", "MWO", "Technicians", "% Completion", "Equipment Used"]
        for i, label in enumerate(labels):
            label_widget = ttk.Label(self.today_frame, text=label, background=self.label_colour)
            label_widget['wraplength'] = 90
            label_widget.grid(row=i, column=0, padx=5, pady=5, sticky="EW")

        # for i in range(6):
        #     for j in range(1,6):
        #         cell = tk.Text(self.today_frame, height=2, wrap=tk.WORD)
        #         cell.grid(row=i, column=j, padx=5, pady=5, sticky="EW")

        self.entry_today_method1 = tk.Entry(self.today_frame, textvariable=self.today_method1_var)
        self.entry_today_method1.grid(row=0, column=1, padx=5, pady=5, sticky="EW")
        self.entry_today_locations1 = tk.Text(self.today_frame, height=3, wrap=tk.WORD)
        self.__set_text(self.entry_today_locations1, self.today_locations1_var.get())
        self.entry_today_locations1.grid(row=1, column=1, padx=5, pady=5, sticky="EW")
        self.entry_today_mwo1 = tk.Entry(self.today_frame, textvariable=self.today_mwo1_var)
        self.entry_today_mwo1.grid(row=2, column=1, padx=5, pady=5, sticky="EW")
        self.entry_today_technicians1 = tk.Text(self.today_frame, height=3, wrap=tk.WORD)
        self.__set_text(self.entry_today_technicians1, self.today_technicians1_var.get())
        self.entry_today_technicians1.grid(row=3, column=1, padx=5, pady=5, sticky="EW")
        self.entry_today_completion1 = tk.Entry(self.today_frame, textvariable=self.today_completion1_var)
        self.entry_today_completion1.grid(row=4, column=1, padx=5, pady=5, sticky="EW")
        self.entry_today_equipment1 = tk.Text(self.today_frame, height=4, wrap=tk.WORD)
        self.__set_text(self.entry_today_equipment1, self.today_equipment1_var.get())
        self.entry_today_equipment1.grid(row=5, column=1, padx=5, pady=5, sticky="EW")

        self.entry_today_method2 = tk.Entry(self.today_frame, textvariable=self.today_method2_var)
        self.entry_today_method2.grid(row=0, column=2, padx=5, pady=5, sticky="EW")
        self.entry_today_locations2 = tk.Text(self.today_frame, height=3, wrap=tk.WORD)
        self.__set_text(self.entry_today_locations2, self.today_locations2_var.get())
        self.entry_today_locations2.grid(row=1, column=2, padx=5, pady=5, sticky="EW")
        self.entry_today_mwo2 = tk.Entry(self.today_frame, textvariable=self.today_mwo2_var)
        self.entry_today_mwo2.grid(row=2, column=2, padx=5, pady=5, sticky="EW")
        self.entry_today_technicians2 = tk.Text(self.today_frame, height=3, wrap=tk.WORD)
        self.__set_text(self.entry_today_technicians2, self.today_technicians2_var.get())
        self.entry_today_technicians2.grid(row=3, column=2, padx=5, pady=5, sticky="EW")
        self.entry_today_completion2 = tk.Entry(self.today_frame, textvariable=self.today_completion2_var)
        self.entry_today_completion2.grid(row=4, column=2, padx=5, pady=5, sticky="EW")
        self.entry_today_equipment2 = tk.Text(self.today_frame, height=4, wrap=tk.WORD)
        self.__set_text(self.entry_today_equipment2, self.today_equipment2_var.get())
        self.entry_today_equipment2.grid(row=5, column=2, padx=5, pady=5, sticky="EW")

        self.entry_today_method3 = tk.Entry(self.today_frame, textvariable=self.today_method3_var)
        self.entry_today_method3.grid(row=0, column=3, padx=5, pady=5, sticky="EW")
        self.entry_today_locations3 = tk.Text(self.today_frame, height=3, wrap=tk.WORD)
        self.__set_text(self.entry_today_locations3, self.today_locations3_var.get())
        self.entry_today_locations3.grid(row=1, column=3, padx=5, pady=5, sticky="EW")
        self.entry_today_mwo3 = tk.Entry(self.today_frame, textvariable=self.today_mwo3_var)
        self.entry_today_mwo3.grid(row=2, column=3, padx=5, pady=5, sticky="EW")
        self.entry_today_technicians3 = tk.Text(self.today_frame, height=3, wrap=tk.WORD)
        self.__set_text(self.entry_today_technicians3, self.today_technicians3_var.get())
        self.entry_today_technicians3.grid(row=3, column=3, padx=5, pady=5, sticky="EW")
        self.entry_today_completion3 = tk.Entry(self.today_frame, textvariable=self.today_completion3_var)
        self.entry_today_completion3.grid(row=4, column=3, padx=5, pady=5, sticky="EW")
        self.entry_today_equipment3 = tk.Text(self.today_frame, height=4, wrap=tk.WORD)
        self.__set_text(self.entry_today_equipment3, self.today_equipment3_var.get())
        self.entry_today_equipment3.grid(row=5, column=3, padx=5, pady=5, sticky="EW")

        self.entry_today_method4 = tk.Entry(self.today_frame, textvariable=self.today_method4_var)
        self.entry_today_method4.grid(row=0, column=4, padx=5, pady=5, sticky="EW")
        self.entry_today_locations4 = tk.Text(self.today_frame, height=3, wrap=tk.WORD)
        self.__set_text(self.entry_today_locations4, self.today_locations4_var.get())
        self.entry_today_locations4.grid(row=1, column=4, padx=5, pady=5, sticky="EW")
        self.entry_today_mwo4 = tk.Entry(self.today_frame, textvariable=self.today_mwo4_var)
        self.entry_today_mwo4.grid(row=2, column=4, padx=5, pady=5, sticky="EW")
        self.entry_today_technicians4 = tk.Text(self.today_frame, height=3, wrap=tk.WORD)
        self.__set_text(self.entry_today_technicians4, self.today_technicians4_var.get())
        self.entry_today_technicians4.grid(row=3, column=4, padx=5, pady=5, sticky="EW")
        self.entry_today_completion4 = tk.Entry(self.today_frame, textvariable=self.today_completion4_var)
        self.entry_today_completion4.grid(row=4, column=4, padx=5, pady=5, sticky="EW")
        self.entry_today_equipment4 = tk.Text(self.today_frame, height=4, wrap=tk.WORD)
        self.__set_text(self.entry_today_equipment4, self.today_equipment4_var.get())
        self.entry_today_equipment4.grid(row=5, column=4, padx=5, pady=5, sticky="EW")

        self.entry_today_method5 = tk.Entry(self.today_frame, textvariable=self.today_method5_var)
        self.entry_today_method5.grid(row=0, column=5, padx=5, pady=5, sticky="EW")
        self.entry_today_locations5 = tk.Text(self.today_frame, height=3, wrap=tk.WORD)
        self.__set_text(self.entry_today_locations5, self.today_locations5_var.get())
        self.entry_today_locations5.grid(row=1, column=5, padx=5, pady=5, sticky="EW")
        self.entry_today_mwo5 = tk.Entry(self.today_frame, textvariable=self.today_mwo5_var)
        self.entry_today_mwo5.grid(row=2, column=5, padx=5, pady=5, sticky="EW")
        self.entry_today_technicians5 = tk.Text(self.today_frame, height=3, wrap=tk.WORD)
        self.__set_text(self.entry_today_technicians5, self.today_technicians5_var.get())
        self.entry_today_technicians5.grid(row=3, column=5, padx=5, pady=5, sticky="EW")
        self.entry_today_completion5 = tk.Entry(self.today_frame, textvariable=self.today_completion5_var)
        self.entry_today_completion5.grid(row=4, column=5, padx=5, pady=5, sticky="EW")
        self.entry_today_equipment5 = tk.Text(self.today_frame, height=4, wrap=tk.WORD)
        self.__set_text(self.entry_today_equipment5, self.today_equipment5_var.get())
        self.entry_today_equipment5.grid(row=5, column=5, padx=5, pady=5, sticky="EW")

    def __create_delays_row(self):
        delays_frame = tk.Frame(self.root, bd=2, relief=tk.RAISED, bg="lightgray", border=5)
        delays_frame.grid(row=2, column=0, padx=5, pady=5, sticky="NSEW")

        delays_frame.columnconfigure(0, weight=1, minsize=110)
        delays_frame.columnconfigure(1, weight=6)
        delays_frame.rowconfigure(0, weight=1)
        delays_frame.rowconfigure(1, weight=1)

        label_delays = ttk.Label(delays_frame, text="Delays", background=self.label_colour)
        label_delays.grid(row=0, column=0, padx=5, pady=5, sticky="EW")

        self.entry_delays = tk.Text(delays_frame, height=4, wrap=tk.WORD)
        self.entry_delays.grid(row=0, column=1, padx=5, pady=5, sticky="EW")

        label_other = ttk.Label(delays_frame, text="Other", background=self.label_colour)
        label_other.grid(row=1, column=0, padx=5, pady=5, sticky="EW")

        self.entry_other = tk.Text(delays_frame, height=4, wrap=tk.WORD)
        self.entry_other.grid(row=1, column=1, padx=5, pady=5, sticky="EW")

    def __create_tomorrow_row(self):
        tomorrow_frame = tk.Frame(self.root, bd=2, relief=tk.RAISED, bg="lightgray", border=5)
        tomorrow_frame.grid(row=3, column=0, padx=5, pady=5, sticky="NSEW")

        tomorrow_frame.columnconfigure(0, weight=1, minsize=110)
        tomorrow_frame.columnconfigure(1, weight=1, minsize=150)
        tomorrow_frame.columnconfigure(2, weight=1, minsize=150)
        tomorrow_frame.columnconfigure(3, weight=1, minsize=150)
        tomorrow_frame.columnconfigure(4, weight=1, minsize=150)
        tomorrow_frame.columnconfigure(5, weight=1, minsize=150)

        tomorrow_frame.rowconfigure(0, weight=1)
        tomorrow_frame.rowconfigure(1, weight=1)
        tomorrow_frame.rowconfigure(2, weight=1)

        #Labels column (first column)
        labels = ["Tomorrow Plan","MWO","Technicians"]
        for i, label in enumerate(labels):
            label_widget = ttk.Label(tomorrow_frame, text=label, background=self.label_colour)
            label_widget['wraplength'] = 90
            label_widget.grid(row=i, column=0, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_plan1 = tk.Text(tomorrow_frame, height=3, wrap=tk.WORD)
        self.entry_tomorrow_plan1.grid(row=0, column=1, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_mwo1 = tk.Entry(tomorrow_frame, textvariable=self.tomorrow_mwo1_var)
        self.entry_tomorrow_mwo1.grid(row=1, column=1, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_technicians1 = tk.Text(tomorrow_frame, height=3, wrap=tk.WORD)
        self.entry_tomorrow_technicians1.grid(row=2, column=1, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_plan2 = tk.Text(tomorrow_frame, height=3, wrap=tk.WORD)
        self.entry_tomorrow_plan2.grid(row=0, column=2, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_mwo2 = tk.Entry(tomorrow_frame, textvariable=self.tomorrow_mwo2_var)
        self.entry_tomorrow_mwo2.grid(row=1, column=2, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_technicians2 = tk.Text(tomorrow_frame, height=3, wrap=tk.WORD)
        self.entry_tomorrow_technicians2.grid(row=2, column=2, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_plan3 = tk.Text(tomorrow_frame, height=3, wrap=tk.WORD)
        self.entry_tomorrow_plan3.grid(row=0, column=3, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_mwo3 = tk.Entry(tomorrow_frame, textvariable=self.tomorrow_mwo3_var)
        self.entry_tomorrow_mwo3.grid(row=1, column=3, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_technicians3 = tk.Text(tomorrow_frame, height=3, wrap=tk.WORD)
        self.entry_tomorrow_technicians3.grid(row=2, column=3, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_plan4 = tk.Text(tomorrow_frame, height=3, wrap=tk.WORD)
        self.entry_tomorrow_plan4.grid(row=0, column=4, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_mwo4 = tk.Entry(tomorrow_frame, textvariable=self.tomorrow_mwo4_var)
        self.entry_tomorrow_mwo4.grid(row=1, column=4, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_technicians4 = tk.Text(tomorrow_frame, height=3, wrap=tk.WORD)
        self.entry_tomorrow_technicians4.grid(row=2, column=4, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_plan5 = tk.Text(tomorrow_frame, height=3, wrap=tk.WORD)
        self.entry_tomorrow_plan5.grid(row=0, column=5, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_mwo5 = tk.Entry(tomorrow_frame, textvariable=self.tomorrow_mwo5_var)
        self.entry_tomorrow_mwo5.grid(row=1, column=5, padx=5, pady=5, sticky="EW")

        self.entry_tomorrow_technicians5 = tk.Text(tomorrow_frame, height=3, wrap=tk.WORD)
        self.entry_tomorrow_technicians5.grid(row=2, column=5, padx=5, pady=5, sticky="EW")

    def __create_access_row(self):
        access_frame = tk.Frame(self.root, bd=2, relief=tk.RAISED, bg="lightgray", border=5)
        access_frame.grid(row=4, column=0, padx=10, pady=10, sticky="EW")

        access_frame.columnconfigure(0, weight=1, minsize=110)
        access_frame.columnconfigure(1, weight=5, minsize=150)

        #Labels column (first column)
        labels = ["Access Requirements"]
        for i, label in enumerate(labels):
            label_widget = ttk.Label(access_frame, text=label, background=self.label_colour)
            label_widget['wraplength'] = 90
            label_widget.grid(row=i, column=0, padx=5, pady=5, sticky="EW")

        self.entry_access_requirements = tk.Text(access_frame, height=3, wrap=tk.WORD)
        self.entry_access_requirements.grid(row=0, column=1, padx=5, pady=5, sticky="EW")

    def __create_equipment_row(self):
        equipment_canvas = tk_scroll.ScrollFrame(self.root)
        equipment_canvas.grid(row=5, column=0, padx=10, pady=10, sticky="EW")


        equipment_frame = tk.Frame(equipment_canvas.viewPort, bd=2, relief=tk.RAISED, bg="lightgray", border=5)
        

        equipment_frame.columnconfigure(0, weight=1, minsize=150)
        equipment_frame.columnconfigure(1, weight=1, minsize=150)
        equipment_frame.columnconfigure(2, weight=1, minsize=150)
        equipment_frame.columnconfigure(3, weight=1, minsize=150)
        equipment_frame.columnconfigure(4, weight=1, minsize=150)


        #Top Row
        Labels = ["Equipment","Serial No","Cal Due","Tag Due","Issues/Comments"]

        for i, label in enumerate(Labels):
            label_widget = ttk.Label(equipment_canvas.viewPort, text=label, background=self.label_colour)
            label_widget.grid(row=0, column=i, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip1 = tk.Text(equipment_canvas.viewPort, height=2, width=15, wrap=tk.WORD)
        self.entry_equip_equip1.grid(row=1, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial1 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number1_var)
        self.entry_equip_serial1.grid(row=1, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due1 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due1_var)
        self.entry_equip_cal_due1.grid(row=1, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due1 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due1_var)
        self.entry_equip_tag_due1.grid(row=1, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues1 = tk.Text(equipment_canvas.viewPort, height=2, wrap=tk.WORD)
        self.entry_equip_issues1.grid(row=1, column=4, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip2 = tk.Text(equipment_canvas.viewPort, height=2, width=15, wrap=tk.WORD)
        self.entry_equip_equip2.grid(row=2, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial2 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number2_var)
        self.entry_equip_serial2.grid(row=2, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due2 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due2_var)
        self.entry_equip_cal_due2.grid(row=2, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due2 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due2_var)
        self.entry_equip_tag_due2.grid(row=2, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues2 = tk.Text(equipment_canvas.viewPort, height=2, wrap=tk.WORD)
        self.entry_equip_issues2.grid(row=2, column=4, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip3 = tk.Text(equipment_canvas.viewPort, height=2, width=15, wrap=tk.WORD)
        self.entry_equip_equip3.grid(row=3, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial3 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number3_var)
        self.entry_equip_serial3.grid(row=3, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due3 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due3_var)
        self.entry_equip_cal_due3.grid(row=3, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due3 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due3_var)
        self.entry_equip_tag_due3.grid(row=3, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues3 = tk.Text(equipment_canvas.viewPort, height=2, wrap=tk.WORD)
        self.entry_equip_issues3.grid(row=3, column=4, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip4 = tk.Text(equipment_canvas.viewPort, height=2, width=15, wrap=tk.WORD)
        self.entry_equip_equip4.grid(row=4, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial4 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number4_var)
        self.entry_equip_serial4.grid(row=4, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due4 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due4_var)
        self.entry_equip_cal_due4.grid(row=4, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due4 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due4_var)
        self.entry_equip_tag_due4.grid(row=4, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues4 = tk.Text(equipment_canvas.viewPort, height=3, wrap=tk.WORD)
        self.entry_equip_issues4.grid(row=4, column=4, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip5 = tk.Text(equipment_canvas.viewPort, height=3, width=15, wrap=tk.WORD)
        self.entry_equip_equip5.grid(row=5, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial5 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number5_var)
        self.entry_equip_serial5.grid(row=5, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due5 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due5_var)
        self.entry_equip_cal_due5.grid(row=5, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due5 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due5_var)
        self.entry_equip_tag_due5.grid(row=5, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues5 = tk.Text(equipment_canvas.viewPort, height=3, wrap=tk.WORD)
        self.entry_equip_issues5.grid(row=5, column=4, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip6 = tk.Text(equipment_canvas.viewPort, height=3, width=15, wrap=tk.WORD)
        self.entry_equip_equip6.grid(row=6, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial6 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number6_var)
        self.entry_equip_serial6.grid(row=6, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due6 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due6_var)
        self.entry_equip_cal_due6.grid(row=6, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due6 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due6_var)
        self.entry_equip_tag_due6.grid(row=6, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues6 = tk.Text(equipment_canvas.viewPort, height=3, wrap=tk.WORD)
        self.entry_equip_issues6.grid(row=6, column=4, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip7 = tk.Text(equipment_canvas.viewPort, height=3, width=15, wrap=tk.WORD)
        self.entry_equip_equip7.grid(row=7, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial7 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number7_var)
        self.entry_equip_serial7.grid(row=7, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due7 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due7_var)
        self.entry_equip_cal_due7.grid(row=7, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due7 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due7_var)
        self.entry_equip_tag_due7.grid(row=7, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues7 = tk.Text(equipment_canvas.viewPort, height=3, wrap=tk.WORD)
        self.entry_equip_issues7.grid(row=7, column=4, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip8 = tk.Text(equipment_canvas.viewPort, height=3, width=15, wrap=tk.WORD)
        self.entry_equip_equip8.grid(row=8, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial8 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number8_var)
        self.entry_equip_serial8.grid(row=8, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due8 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due8_var)
        self.entry_equip_cal_due8.grid(row=8, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due8 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due8_var)
        self.entry_equip_tag_due8.grid(row=8, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues8 = tk.Text(equipment_canvas.viewPort, height=3, wrap=tk.WORD)
        self.entry_equip_issues8.grid(row=8, column=4, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip9 = tk.Text(equipment_canvas.viewPort, height=3, width=15, wrap=tk.WORD)
        self.entry_equip_equip9.grid(row=9, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial9 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number9_var)
        self.entry_equip_serial9.grid(row=9, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due9 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due9_var)
        self.entry_equip_cal_due9.grid(row=9, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due9 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due9_var)
        self.entry_equip_tag_due9.grid(row=9, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues9 = tk.Text(equipment_canvas.viewPort, height=3, wrap=tk.WORD)
        self.entry_equip_issues9.grid(row=9, column=4, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip10 = tk.Text(equipment_canvas.viewPort, height=3, width=15, wrap=tk.WORD)
        self.entry_equip_equip10.grid(row=10, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial10 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number10_var)
        self.entry_equip_serial10.grid(row=10, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due10 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due10_var)
        self.entry_equip_cal_due10.grid(row=10, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due10 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due10_var)
        self.entry_equip_tag_due10.grid(row=10, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues10 = tk.Text(equipment_canvas.viewPort, height=3, wrap=tk.WORD)
        self.entry_equip_issues10.grid(row=10, column=4, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip11 = tk.Text(equipment_canvas.viewPort, height=3, width=15, wrap=tk.WORD)
        self.entry_equip_equip11.grid(row=11, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial11 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number11_var)
        self.entry_equip_serial11.grid(row=11, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due11 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due11_var)
        self.entry_equip_cal_due11.grid(row=11, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due11 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due11_var)
        self.entry_equip_tag_due11.grid(row=11, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues11 = tk.Text(equipment_canvas.viewPort, height=3, wrap=tk.WORD)
        self.entry_equip_issues11.grid(row=11, column=4, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip12 = tk.Text(equipment_canvas.viewPort, height=3, width=15, wrap=tk.WORD)
        self.entry_equip_equip12.grid(row=12, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial12 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number12_var)
        self.entry_equip_serial12.grid(row=12, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due12 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due12_var)
        self.entry_equip_cal_due12.grid(row=12, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due12 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due12_var)
        self.entry_equip_tag_due12.grid(row=12, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues12 = tk.Text(equipment_canvas.viewPort, height=3, wrap=tk.WORD)
        self.entry_equip_issues12.grid(row=12, column=4, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip13 = tk.Text(equipment_canvas.viewPort, height=3, width=15, wrap=tk.WORD)
        self.entry_equip_equip13.grid(row=13, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial13 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number13_var)
        self.entry_equip_serial13.grid(row=13, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due13 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due13_var)
        self.entry_equip_cal_due13.grid(row=13, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due13 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due13_var)
        self.entry_equip_tag_due13.grid(row=13, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues13 = tk.Text(equipment_canvas.viewPort, height=3, wrap=tk.WORD)
        self.entry_equip_issues13.grid(row=13, column=4, padx=5, pady=5, sticky="EW")

        self.entry_equip_equip14 = tk.Text(equipment_canvas.viewPort, height=3, width=15, wrap=tk.WORD)
        self.entry_equip_equip14.grid(row=14, column=0, padx=5, pady=5, sticky="EW")

        self.entry_equip_serial14 = tk.Entry(equipment_canvas.viewPort, textvariable=self.serial_number14_var)
        self.entry_equip_serial14.grid(row=14, column=1, padx=5, pady=5, sticky="EW")

        self.entry_equip_cal_due14 = tk.Entry(equipment_canvas.viewPort, textvariable=self.cal_due14_var)
        self.entry_equip_cal_due14.grid(row=14, column=2, padx=5, pady=5, sticky="EW")

        self.entry_equip_tag_due14 = tk.Entry(equipment_canvas.viewPort, textvariable=self.tag_due14_var)
        self.entry_equip_tag_due14.grid(row=14, column=3, padx=5, pady=5, sticky="EW")

        self.entry_equip_issues14 = tk.Text(equipment_canvas.viewPort, height=3, wrap=tk.WORD)
        self.entry_equip_issues14.grid(row=14, column=4, padx=5, pady=5, sticky="EW")

    def __create_gangbox_row(self):
        gangbox_frame = tk.Frame(self.root, bd=2, relief=tk.RAISED, bg="lightgray", border=5)
        gangbox_frame.grid(row=6, column=0, padx=10, pady=10, sticky="EW")

        gangbox_frame.columnconfigure(0, weight=1, minsize=110)
        gangbox_frame.columnconfigure(1, weight=5, minsize=150)

        #Labels column (first column)
        labels = ["Gangbox Inventory"]
        for i, label in enumerate(labels):
            label_widget = ttk.Label(gangbox_frame, text=label, background=self.label_colour)
            label_widget['wraplength'] = 90
            label_widget.grid(row=i, column=0, padx=5, pady=5, sticky="EW")

        self.entry_gangbox_inventory = tk.Text(gangbox_frame, height=3, wrap=tk.WORD)
        self.entry_gangbox_inventory.grid(row=0, column=1, padx=5, pady=5, sticky="EW")

    def __create_required_row(self):
        required_frame = tk.Frame(self.root, bd=2, relief=tk.RAISED, bg="lightgray", border=5)
        required_frame.grid(row=7, column=0, padx=10, pady=10, sticky="EW")

        required_frame.columnconfigure(0, weight=1, minsize=110)
        required_frame.columnconfigure(1, weight=5, minsize=150)

        #Labels column (first column)
        labels = ["Missing / Damaged","Items Required"]
        for i, label in enumerate(labels):
            label_widget = ttk.Label(required_frame, text=label, background=self.label_colour)
            label_widget['wraplength'] = 90
            label_widget.grid(row=i, column=0, padx=5, pady=5, sticky="EW")

        self.entry_missing = tk.Text(required_frame, height=3, wrap=tk.WORD)
        self.entry_missing.grid(row=0, column=1, padx=5, pady=5, sticky="EW")

        self.entry_items_required = tk.Text(required_frame, height=3, wrap=tk.WORD)
        self.entry_items_required.grid(row=1, column=1, padx=5, pady=5, sticky="EW")

    def __create_buttons_row(self):
        buttons_frame = tk.Frame(self.root, bd=2, relief=tk.RAISED, bg="lightgray", border=5)
        buttons_frame.grid(row=8, column=0, padx=10, pady=10, sticky="EW")

        buttons_frame.columnconfigure(0, weight=1)
        buttons_frame.columnconfigure(1, weight=1)
        buttons_frame.columnconfigure(2, weight=1)
        buttons_frame.columnconfigure(3, weight=1)
        buttons_frame.columnconfigure(4, weight=1)

        button_save = ttk.Button(buttons_frame, text="Accept", command=self.__get_fields)
        button_save.grid(row=0, column=0, padx=5, pady=5, sticky="EW")

        button_load = ttk.Button(buttons_frame, text="Quarantine", command=None)
        button_load.grid(row=0, column=1, padx=5, pady=5, sticky="EW")

        button_quit = ttk.Button(buttons_frame, text="Quit", command=self.root.quit)
        button_quit.grid(row=0, column=4, padx=5, pady=5, sticky="EW")

        # Function to set the contents of the Text widget
    def __set_text(self, widget:tk.Text, new_text:str):
        widget.delete("1.0", tk.END)  # Clear existing content
        widget.insert("1.0", new_text)  # Insert new content

    def __get_text_content(self, widget:tk.Text) -> str:
        return widget.get("1.0", "end-1c")  # "1.0" is the start, "end-1c" excludes the trailing newline
    
    def populate(self, data:dict):


        #Top row
        self.date_var.set(data.get("date", ""))
        self.platform_var.set(data.get("platform", ""))
        self.oim_var.set(data.get("oim", ""))

        # Today row
        #Data form, list of dict objects, index of list = method number - 1
        today_data = data.get("today", [])
        if today_data:
            self.today_method1_var.set(today_data[0].get("method", ""))
            self.today_locations1_var.set(today_data[0].get("location", ""))
            self.today_mwo1_var.set(today_data[0].get("mwo", ""))
            self.today_technicians1_var.set(today_data[0].get("technicians", ""))
            self.today_completion1_var.set(today_data[0].get("completion", ""))
            self.today_equipment1_var.set(today_data[0].get("equipment", ""))
            if len(today_data) > 1:
                self.today_method2_var.set(today_data[1].get("method", ""))
                self.today_locations2_var.set(today_data[1].get("location", ""))
                self.today_mwo2_var.set(today_data[1].get("mwo", ""))
                self.today_technicians2_var.set(today_data[1].get("technicians", ""))
                self.today_completion2_var.set(today_data[1].get("completion", ""))
                self.today_equipment2_var.set(today_data[1].get("equipment", ""))
            if len(today_data) > 2:
                self.today_method3_var.set(today_data[2].get("method", ""))
                self.today_locations3_var.set(today_data[2].get("location", ""))
                self.today_mwo3_var.set(today_data[2].get("mwo", ""))
                self.today_technicians3_var.set(today_data[2].get("technicians", ""))
                self.today_completion3_var.set(today_data[2].get("completion", ""))
                self.today_equipment3_var.set(today_data[2].get("equipment", ""))
            if len(today_data) > 3:
                self.today_method4_var.set(today_data[3].get("method", ""))
                self.today_locations4_var.set(today_data[3].get("location", ""))
                self.today_mwo4_var.set(today_data[3].get("mwo", ""))
                self.today_technicians4_var.set(today_data[3].get("technicians", ""))
                self.today_completion4_var.set(today_data[3].get("completion", ""))
                self.today_equipment4_var.set(today_data[3].get("equipment", ""))
            if len(today_data) > 4:
                self.today_method5_var.set(today_data[4].get("method", ""))
                self.today_locations5_var.set(today_data[4].get("location", ""))
                self.today_mwo5_var.set(today_data[4].get("mwo", ""))
                self.today_technicians5_var.set(today_data[4].get("technicians", ""))
                self.today_completion5_var.set(today_data[4].get("completion", ""))
                self.today_equipment5_var.set(today_data[4].get("equipment", ""))


            self.__set_text(self.entry_today_locations1, self.today_locations1_var.get())
            self.__set_text(self.entry_today_locations2, self.today_locations2_var.get())
            self.__set_text(self.entry_today_locations3, self.today_locations3_var.get())
            self.__set_text(self.entry_today_locations4, self.today_locations4_var.get())
            self.__set_text(self.entry_today_locations5, self.today_locations5_var.get())
            self.__set_text(self.entry_today_technicians1, self.today_technicians1_var.get())
            self.__set_text(self.entry_today_technicians2, self.today_technicians2_var.get())
            self.__set_text(self.entry_today_technicians3, self.today_technicians3_var.get())
            self.__set_text(self.entry_today_technicians4, self.today_technicians4_var.get())
            self.__set_text(self.entry_today_technicians5, self.today_technicians5_var.get())
            self.__set_text(self.entry_today_equipment1, self.today_equipment1_var.get())
            self.__set_text(self.entry_today_equipment2, self.today_equipment2_var.get())
            self.__set_text(self.entry_today_equipment3, self.today_equipment3_var.get())
            self.__set_text(self.entry_today_equipment4, self.today_equipment4_var.get())
            self.__set_text(self.entry_today_equipment5, self.today_equipment5_var.get())

        # Delays row
        self.delays_var.set(data.get("delays", ""))
        self.other_var.set(data.get("other", ""))
        self.__set_text(self.entry_delays, self.delays_var.get())
        self.__set_text(self.entry_other, self.other_var.get())

        # Tomorrow row
        tomorrow_data = data.get("tomorrow", [])
        if tomorrow_data:
            self.tomorrow_plan1_var.set(tomorrow_data[0].get("plan", ""))
            self.tomorrow_mwo1_var.set(tomorrow_data[0].get("mwo", ""))
            self.tomorrow_technicians1_var.set(tomorrow_data[0].get("technicians", ""))
            if len(tomorrow_data) > 1:
                self.tomorrow_plan2_var.set(tomorrow_data[1].get("plan", ""))
                self.tomorrow_mwo2_var.set(tomorrow_data[1].get("mwo", ""))
                self.tomorrow_technicians2_var.set(tomorrow_data[1].get("technicians", ""))
            if len(tomorrow_data) > 2:
                self.tomorrow_plan3_var.set(tomorrow_data[2].get("plan", ""))
                self.tomorrow_mwo3_var.set(tomorrow_data[2].get("mwo", ""))
                self.tomorrow_technicians3_var.set(tomorrow_data[2].get("technicians", ""))
            if len(tomorrow_data) > 3:
                self.tomorrow_plan4_var.set(tomorrow_data[3].get("plan", ""))
                self.tomorrow_mwo4_var.set(tomorrow_data[3].get("mwo", ""))
                self.tomorrow_technicians4_var.set(tomorrow_data[3].get("technicians", ""))
            if len(tomorrow_data) > 4:
                self.tomorrow_plan5_var.set(tomorrow_data[4].get("plan", ""))
                self.tomorrow_mwo5_var.set(tomorrow_data[4].get("mwo", ""))
                self.tomorrow_technicians5_var.set(tomorrow_data[4].get("technicians", ""))

            self.__set_text(self.entry_tomorrow_plan1, self.tomorrow_plan1_var.get())
            self.__set_text(self.entry_tomorrow_plan2, self.tomorrow_plan2_var.get())
            self.__set_text(self.entry_tomorrow_plan3, self.tomorrow_plan3_var.get())
            self.__set_text(self.entry_tomorrow_plan4, self.tomorrow_plan4_var.get())
            self.__set_text(self.entry_tomorrow_plan5, self.tomorrow_plan5_var.get())
            self.__set_text(self.entry_tomorrow_technicians1, self.tomorrow_technicians1_var.get())
            self.__set_text(self.entry_tomorrow_technicians2, self.tomorrow_technicians2_var.get())
            self.__set_text(self.entry_tomorrow_technicians3, self.tomorrow_technicians3_var.get())
            self.__set_text(self.entry_tomorrow_technicians4, self.tomorrow_technicians4_var.get())
            self.__set_text(self.entry_tomorrow_technicians5, self.tomorrow_technicians5_var.get())

        # Access requirements
        self.access_requirements_var.set(data.get("access_requirements", ""))
        self.__set_text(self.entry_access_requirements, self.access_requirements_var.get())

        # Equipment row
        equipment_data = data.get("equipment", [])
        if equipment_data:
            self.equipment1_var.set(equipment_data[0].get("equipment", ""))
            self.serial_number1_var.set(equipment_data[0].get("serial_number", ""))
            self.cal_due1_var.set(equipment_data[0].get("cal_due", ""))
            self.tag_due1_var.set(equipment_data[0].get("tag_due", ""))
            self.issues_comments1_var.set(equipment_data[0].get("issues", ""))
            if len(equipment_data) > 1:
                self.equipment2_var.set(equipment_data[1].get("equipment", ""))
                self.serial_number2_var.set(equipment_data[1].get("serial_number", ""))
                self.cal_due2_var.set(equipment_data[1].get("cal_due", ""))
                self.tag_due2_var.set(equipment_data[1].get("tag_due", ""))
                self.issues_comments2_var.set(equipment_data[1].get("issues", ""))
            if len(equipment_data) > 2:
                self.equipment3_var.set(equipment_data[2].get("equipment", ""))
                self.serial_number3_var.set(equipment_data[2].get("serial_number", ""))
                self.cal_due3_var.set(equipment_data[2].get("cal_due", ""))
                self.tag_due3_var.set(equipment_data[2].get("tag_due", ""))
                self.issues_comments3_var.set(equipment_data[2].get("issues", ""))
            if len(equipment_data) > 3:
                self.equipment4_var.set(equipment_data[3].get("equipment", ""))
                self.serial_number4_var.set(equipment_data[3].get("serial_number", ""))
                self.cal_due4_var.set(equipment_data[3].get("cal_due", ""))
                self.tag_due4_var.set(equipment_data[3].get("tag_due", ""))
                self.issues_comments4_var.set(equipment_data[3].get("issues", ""))
            if len(equipment_data) > 4:
                self.equipment5_var.set(equipment_data[4].get("equipment", ""))
                self.serial_number5_var.set(equipment_data[4].get("serial_number", ""))
                self.cal_due5_var.set(equipment_data[4].get("cal_due", ""))
                self.tag_due5_var.set(equipment_data[4].get("tag_due", ""))
                self.issues_comments5_var.set(equipment_data[4].get("issues", ""))
            if len(equipment_data) > 5:
                self.equipment6_var.set(equipment_data[5].get("equipment", ""))
                self.serial_number6_var.set(equipment_data[5].get("serial_number", ""))
                self.cal_due6_var.set(equipment_data[5].get("cal_due", ""))
                self.tag_due6_var.set(equipment_data[5].get("tag_due", ""))
                self.issues_comments6_var.set(equipment_data[5].get("issues", ""))
            if len(equipment_data) > 6:
                self.equipment7_var.set(equipment_data[6].get("equipment", ""))
                self.serial_number7_var.set(equipment_data[6].get("serial_number", ""))
                self.cal_due7_var.set(equipment_data[6].get("cal_due", ""))
                self.tag_due7_var.set(equipment_data[6].get("tag_due", ""))
                self.issues_comments7_var.set(equipment_data[6].get("issues", ""))
            if len(equipment_data) > 7:
                self.equipment8_var.set(equipment_data[7].get("equipment", ""))
                self.serial_number8_var.set(equipment_data[7].get("serial_number", ""))
                self.cal_due8_var.set(equipment_data[7].get("cal_due", ""))
                self.tag_due8_var.set(equipment_data[7].get("tag_due", ""))
                self.issues_comments8_var.set(equipment_data[7].get("issues", ""))
            if len(equipment_data) > 8:
                self.equipment9_var.set(equipment_data[8].get("equipment", ""))
                self.serial_number9_var.set(equipment_data[8].get("serial_number", ""))
                self.cal_due9_var.set(equipment_data[8].get("cal_due", ""))
                self.tag_due9_var.set(equipment_data[8].get("tag_due", ""))
                self.issues_comments9_var.set(equipment_data[8].get("issues", ""))
            if len(equipment_data) > 9:
                self.equipment10_var.set(equipment_data[9].get("equipment", ""))
                self.serial_number10_var.set(equipment_data[9].get("serial_number", ""))
                self.cal_due10_var.set(equipment_data[9].get("cal_due", ""))
                self.tag_due10_var.set(equipment_data[9].get("tag_due", ""))
                self.issues_comments10_var.set(equipment_data[9].get("issues", ""))
            if len(equipment_data) > 10:
                self.equipment11_var.set(equipment_data[10].get("equipment", ""))
                self.serial_number11_var.set(equipment_data[10].get("serial_number", ""))
                self.cal_due11_var.set(equipment_data[10].get("cal_due", ""))
                self.tag_due11_var.set(equipment_data[10].get("tag_due", ""))
                self.issues_comments11_var.set(equipment_data[10].get("issues", ""))
            if len(equipment_data) > 11:
                self.equipment12_var.set(equipment_data[11].get("equipment", ""))
                self.serial_number12_var.set(equipment_data[11].get("serial_number", ""))
                self.cal_due12_var.set(equipment_data[11].get("cal_due", ""))
                self.tag_due12_var.set(equipment_data[11].get("tag_due", ""))
                self.issues_comments12_var.set(equipment_data[11].get("issues", ""))
            if len(equipment_data) > 12:
                self.equipment13_var.set(equipment_data[12].get("equipment", ""))
                self.serial_number13_var.set(equipment_data[12].get("serial_number", ""))
                self.cal_due13_var.set(equipment_data[12].get("cal_due", ""))
                self.tag_due13_var.set(equipment_data[12].get("tag_due", ""))
                self.issues_comments13_var.set(equipment_data[12].get("issues", ""))
            if len(equipment_data) > 13:
                self.equipment14_var.set(equipment_data[13].get("equipment", ""))
                self.serial_number14_var.set(equipment_data[13].get("serial_number", ""))
                self.cal_due14_var.set(equipment_data[13].get("cal_due", ""))
                self.tag_due14_var.set(equipment_data[13].get("tag_due", ""))
                self.issues_comments14_var.set(equipment_data[13].get("issues", ""))

            self.__set_text(self.entry_equip_equip1, self.equipment1_var.get())
            self.__set_text(self.entry_equip_issues1, self.issues_comments1_var.get())
            self.__set_text(self.entry_equip_equip2, self.equipment2_var.get())
            self.__set_text(self.entry_equip_issues2, self.issues_comments2_var.get())
            self.__set_text(self.entry_equip_equip3, self.equipment3_var.get())
            self.__set_text(self.entry_equip_issues3, self.issues_comments3_var.get())
            self.__set_text(self.entry_equip_equip4, self.equipment4_var.get())
            self.__set_text(self.entry_equip_issues4, self.issues_comments4_var.get())
            self.__set_text(self.entry_equip_equip5, self.equipment5_var.get())
            self.__set_text(self.entry_equip_issues5, self.issues_comments5_var.get())
            self.__set_text(self.entry_equip_equip6, self.equipment6_var.get())
            self.__set_text(self.entry_equip_issues6, self.issues_comments6_var.get())
            self.__set_text(self.entry_equip_equip7, self.equipment7_var.get())
            self.__set_text(self.entry_equip_issues7, self.issues_comments7_var.get())
            self.__set_text(self.entry_equip_equip8, self.equipment8_var.get())
            self.__set_text(self.entry_equip_issues8, self.issues_comments8_var.get())
            self.__set_text(self.entry_equip_equip9, self.equipment9_var.get())
            self.__set_text(self.entry_equip_issues9, self.issues_comments9_var.get())
            self.__set_text(self.entry_equip_equip10, self.equipment10_var.get())
            self.__set_text(self.entry_equip_issues10, self.issues_comments10_var.get())
            self.__set_text(self.entry_equip_equip11, self.equipment11_var.get())
            self.__set_text(self.entry_equip_issues11, self.issues_comments11_var.get())
            self.__set_text(self.entry_equip_equip12, self.equipment12_var.get())
            self.__set_text(self.entry_equip_issues12, self.issues_comments12_var.get())
            self.__set_text(self.entry_equip_equip13, self.equipment13_var.get())
            self.__set_text(self.entry_equip_issues13, self.issues_comments13_var.get())
            self.__set_text(self.entry_equip_equip14, self.equipment14_var.get())
            self.__set_text(self.entry_equip_issues14, self.issues_comments14_var.get())

        # Gangbox row
        self.gangbox_var.set(data.get("gangbox_inventory", ""))
        self.__set_text(self.entry_gangbox_inventory, self.gangbox_var.get())

        # Missing/ Damaged row
        self.missing_var.set(data.get("missing_damaged", ""))
        self.required_var.set(data.get("items_required", ""))
        self.__set_text(self.entry_missing, self.missing_var.get())
        self.__set_text(self.entry_items_required, self.required_var.get())

    def __get_fields(self) -> dict:
        data = {}

        # Top row
        data["date"] = self.date_var.get()
        data["platform"] = self.platform_var.get()
        data["oim"] = self.oim_var.get()

        # Today row
        data["today"] = []
        data["today"].append({
            "method": self.today_method1_var.get(),
            "location": self.__get_text_content(self.entry_today_locations1),
            "mwo": self.today_mwo1_var.get(),
            "technicians": self.__get_text_content(self.entry_today_technicians1),
            "completion": self.today_completion1_var.get(),
            "equipment": self.__get_text_content(self.entry_today_equipment1)
        })
        data["today"].append({
            "method": self.today_method2_var.get(),
            "location": self.__get_text_content(self.entry_today_locations2),
            "mwo": self.today_mwo2_var.get(),
            "technicians": self.__get_text_content(self.entry_today_technicians2),
            "completion": self.today_completion2_var.get(),
            "equipment": self.__get_text_content(self.entry_today_equipment2)
        })
        data["today"].append({
            "method": self.today_method3_var.get(),
            "location": self.__get_text_content(self.entry_today_locations3),
            "mwo": self.today_mwo3_var.get(),
            "technicians": self.__get_text_content(self.entry_today_technicians3),
            "completion": self.today_completion3_var.get(),
            "equipment": self.__get_text_content(self.entry_today_equipment3)
        })
        data["today"].append({
            "method": self.today_method4_var.get(),
            "location": self.__get_text_content(self.entry_today_locations4),
            "mwo": self.today_mwo4_var.get(),
            "technicians": self.__get_text_content(self.entry_today_technicians4),
            "completion": self.today_completion4_var.get(),
            "equipment": self.__get_text_content(self.entry_today_equipment4)
        })
        data["today"].append({
            "method": self.today_method5_var.get(),
            "location": self.__get_text_content(self.entry_today_locations5),
            "mwo": self.today_mwo5_var.get(),
            "technicians": self.__get_text_content(self.entry_today_technicians5),
            "completion": self.today_completion5_var.get(),
            "equipment": self.__get_text_content(self.entry_today_equipment5)
        })

        # Delays row
        data["delays"] = self.__get_text_content(self.entry_delays)
        data["other"] = self.__get_text_content(self.entry_other)

        # Tomorrow row
        data["tomorrow"] = []
        data["tomorrow"].append({
            "plan": self.__get_text_content(self.entry_tomorrow_plan1),
            "mwo": self.tomorrow_mwo1_var.get(),
            "technicians": self.__get_text_content(self.entry_tomorrow_technicians1)
        })
        data["tomorrow"].append({
            "plan": self.__get_text_content(self.entry_tomorrow_plan2),
            "mwo": self.tomorrow_mwo2_var.get(),
            "technicians": self.__get_text_content(self.entry_tomorrow_technicians2)
        })
        data["tomorrow"].append({
            "plan": self.__get_text_content(self.entry_tomorrow_plan3),
            "mwo": self.tomorrow_mwo3_var.get(),
            "technicians": self.__get_text_content(self.entry_tomorrow_technicians3)
        })
        data["tomorrow"].append({
            "plan": self.__get_text_content(self.entry_tomorrow_plan4),
            "mwo": self.tomorrow_mwo4_var.get(),
            "technicians": self.__get_text_content(self.entry_tomorrow_technicians4)
        })
        data["tomorrow"].append({
            "plan": self.__get_text_content(self.entry_tomorrow_plan5),
            "mwo": self.tomorrow_mwo5_var.get(),
            "technicians": self.__get_text_content(self.entry_tomorrow_technicians5)
        })

        # Access row
        data["access_requirements"] = self.__get_text_content(self.entry_access_requirements)

        # Equipment row
        data["equipment"] = []
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip1),
            "serial_number": self.serial_number1_var.get(),
            "cal_due": self.cal_due1_var.get(),
            "tag_due": self.tag_due1_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues1)
        })
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip2),
            "serial_number": self.serial_number2_var.get(),
            "cal_due": self.cal_due2_var.get(),
            "tag_due": self.tag_due2_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues2)
        })
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip3),
            "serial_number": self.serial_number3_var.get(),
            "cal_due": self.cal_due3_var.get(),
            "tag_due": self.tag_due3_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues3)
        })
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip4),
            "serial_number": self.serial_number4_var.get(),
            "cal_due": self.cal_due4_var.get(),
            "tag_due": self.tag_due4_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues4)
        })
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip5),
            "serial_number": self.serial_number5_var.get(),
            "cal_due": self.cal_due5_var.get(),
            "tag_due": self.tag_due5_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues5)
        })
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip6),
            "serial_number": self.serial_number6_var.get(),
            "cal_due": self.cal_due6_var.get(),
            "tag_due": self.tag_due6_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues6)
        })
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip7),
            "serial_number": self.serial_number7_var.get(),
            "cal_due": self.cal_due7_var.get(),
            "tag_due": self.tag_due7_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues7)
        })
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip8),
            "serial_number": self.serial_number8_var.get(),
            "cal_due": self.cal_due8_var.get(),
            "tag_due": self.tag_due8_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues8)
        })
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip9),
            "serial_number": self.serial_number9_var.get(),
            "cal_due": self.cal_due9_var.get(),
            "tag_due": self.tag_due9_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues9)
        })
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip10),
            "serial_number": self.serial_number10_var.get(),
            "cal_due": self.cal_due10_var.get(),
            "tag_due": self.tag_due10_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues10)
        })
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip11),
            "serial_number": self.serial_number11_var.get(),
            "cal_due": self.cal_due11_var.get(),
            "tag_due": self.tag_due11_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues11)
        })
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip12),
            "serial_number": self.serial_number12_var.get(),
            "cal_due": self.cal_due12_var.get(),
            "tag_due": self.tag_due12_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues12)
        })
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip13),
            "serial_number": self.serial_number13_var.get(),
            "cal_due": self.cal_due13_var.get(),
            "tag_due": self.tag_due13_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues13)
        })
        data["equipment"].append({
            "equipment": self.__get_text_content(self.entry_equip_equip14),
            "serial_number": self.serial_number14_var.get(),
            "cal_due": self.cal_due14_var.get(),
            "tag_due": self.tag_due14_var.get(),
            "issues": self.__get_text_content(self.entry_equip_issues14)
        })

        # Gangbox row
        data["gangbox_inventory"] = self.__get_text_content(self.entry_gangbox_inventory)

        # Missing/Damaged Items
        data["missing_damaged"] = self.__get_text_content(self.entry_missing)

        # Items Required
        data["items_required"] = self.__get_text_content(self.entry_items_required)

        return data

        