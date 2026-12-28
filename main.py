import os
import tkinter as tk
from tkinter import ttk
import database as db
import setup_db

if not os.path.exists(db.DB_PATH):
    setup_db.setup_database()

root = tk.Tk()
root.title("Vehicle Maintenance System")
root.geometry("1000x750")
root.configure(bg="#1e1e1e")

#Success/failure message
def show(frame):
    frame.tkraise()

def set_status(msg):
    status_label.config(text=msg)

def clear_status():
    status_label.config(text="")

def clear_table():
    for item in table.get_children():
        table.delete(item)
    table["columns"] = ()

def display_table(rows, columns):
    clear_table()
    if not rows:
        return
    table["columns"] = columns
    for col in columns:
        table.heading(col, text=col, anchor="center")
        table.column(col, width=130, minwidth=80, anchor="center", stretch=True)
    for row in rows:
        table.insert("", tk.END, values=row)

def safe_with_success(func, success_msg):
    try:
        func()
        set_status(success_msg)
    except Exception as e:
        set_status(f"ERROR: {e}")

def clear_result():
    clear_status()
    clear_table()

#Header with help button
header_frame = tk.Frame(root, bg="#1e1e1e", height=40)
header_frame.pack(fill="x", padx=10, pady=(5, 0))
header_frame.pack_propagate(False)

#Container for frames
container = tk.Frame(root, bg="#1e1e1e")
container.pack(fill="both", expand=True)

container.grid_rowconfigure(0, weight=1)
container.grid_columnconfigure(0, weight=1)

frames = {}
for name in ["menu", "owner", "vehicle", "driver", "maintenance", "service_center", "insurance", "search", "help"]:
    f = tk.Frame(container, bg="#1e1e1e")
    f.grid(row=0, column=0, sticky="nsew")
    frames[name] = f

#Output
output_frame = tk.Frame(root, bg="#000000", bd=1, relief="solid", width=760, height=260)
output_frame.pack(padx=100, pady=(0,10))
output_frame.pack_propagate(False)

status_label = tk.Label(output_frame, text="", anchor="w",
                        bg="#000000", fg="#00ff00",
                        font=("Consolas", 12, "bold"))
status_label.pack(fill="x", padx=6, pady=(6, 4))

table_frame = tk.Frame(output_frame, bg="#000000")
table_frame.pack(fill="both", expand=True, padx=6, pady=(0,6))

style = ttk.Style()
style.theme_use(style.theme_use())
style.configure("White.Treeview",
                background="#ffffff",
                fieldbackground="#ffffff",
                foreground="#000000",
                rowheight=24)
style.configure("White.Treeview.Heading",
                background="#ffffff",
                foreground="#000000",
                relief="flat")
style.map("White.Treeview",
          background=[("selected", "#d9d9d9")],
          foreground=[("selected", "#000000")])

table_scroll_y = tk.Scrollbar(table_frame, orient="vertical")
table_scroll_x = tk.Scrollbar(table_frame, orient="horizontal")

table = ttk.Treeview(table_frame, style="White.Treeview", show="headings",
                     height=10,
                     yscrollcommand=table_scroll_y.set,
                     xscrollcommand=table_scroll_x.set)

table_scroll_y.config(command=table.yview)
table_scroll_x.config(command=table.xview)

table_scroll_y.pack(side="right", fill="y")
table_scroll_x.pack(side="bottom", fill="x")
table.pack(fill="both", expand=True)

#Help button in header (after frames are created in loop above)
help_btn = tk.Button(header_frame, text="?", font=("Arial", 14, "bold"),
                     fg="white", bg="#444444", width=3, height=1,
                     command=lambda: show(frames["help"]))
help_btn.pack(side="right", padx=5, pady=5)

#Menu
menu = frames["menu"]
mc = tk.Frame(menu, bg="#1e1e1e")
mc.pack(expand=True)

tk.Label(mc, text="VMS",
         font=("Arial", 36, "bold"),
         fg="white", bg="#1e1e1e").pack(pady=(20, 5))
tk.Label(mc, text="Vehicle Maintenance System",
         font=("Arial", 14),
         fg="white", bg="#1e1e1e").pack(pady=(0, 20))

for t, f in [
    ("Owner", "owner"),
    ("Vehicle", "vehicle"),
    ("Driver", "driver"),
    ("Maintenance", "maintenance"),
    ("Service Center", "service_center"),
    ("Insurance", "insurance"),
    ("Search", "search")
]:
    tk.Button(mc, text=t, width=25, height=2,
              command=lambda x=f: show(frames[x])).pack(pady=8)

#Owner
o = frames["owner"]
oc = tk.Frame(o, bg="#1e1e1e")
oc.pack(expand=True)

tk.Label(oc, text="OWNER", font=("Arial", 18, "bold"),
         fg="white", bg="#1e1e1e").pack()

owner = {}
form = tk.Frame(oc, bg="#1e1e1e")
form.pack()

for l in ["OwnerID", "Name", "Address"]:
    row = tk.Frame(form, bg="#1e1e1e")
    row.pack(pady=3)
    tk.Label(row, text=l, fg="white", bg="#1e1e1e", width=12).pack(side="left")
    e = tk.Entry(row, width=30)
    e.pack(side="left")
    owner[l] = e

owner_phone_frame = tk.LabelFrame(oc, text="Owner Phones", fg="white", bg="#1e1e1e",
                                 bd=1, labelanchor="n", font=("Arial", 10, "bold"))
owner_phone_frame.pack(pady=10, fill="x", padx=10)

owner_phone = tk.Entry(owner_phone_frame, width=25)
row = tk.Frame(owner_phone_frame, bg="#1e1e1e")
row.pack(pady=5)
tk.Label(row, text="Phone", fg="white", bg="#1e1e1e", width=12).pack(side="left")
owner_phone.pack(side="left")

tk.Button(owner_phone_frame, text="Add Phone",
          command=lambda: safe_with_success(lambda: db.add_owner_phone(
              int(owner["OwnerID"].get()),
              owner_phone.get()
          ), "Successfully added owner phone")).pack(side="left", padx=5, pady=5)

tk.Button(owner_phone_frame, text="View Phones",
          command=lambda: (
              clear_result(),
              display_table(db.get_owner_phones(int(owner["OwnerID"].get())), ["OwnerID", "PhoneNumber"]),
              set_status("Viewed owner phones")
          )).pack(side="left", padx=5, pady=5)

tk.Button(owner_phone_frame, text="Delete Phone",
          command=lambda: safe_with_success(lambda: db.delete_owner_phone(
              int(owner["OwnerID"].get()),
              owner_phone.get()
          ), "Successfully deleted owner phone")).pack(side="left", padx=5, pady=5)

btn = tk.Frame(oc, bg="#1e1e1e")
btn.pack(pady=10)

tk.Button(btn, text="Add", width=12,
          command=lambda: safe_with_success(lambda: db.add_owner(
              int(owner["OwnerID"].get()),
              owner["Name"].get(),
              owner["Address"].get()
          ), "Successfully added owner")).pack(side="left", padx=5)

tk.Button(btn, text="View", width=12,
          command=lambda: (
              clear_result(),
              display_table(db.get_all_owners(), ["OwnerID", "Name", "Address"]),
              set_status("Viewed all owners")
          )).pack(side="left", padx=5)

tk.Button(btn, text="Update", width=12,
          command=lambda: safe_with_success(lambda: db.update_owner(
              int(owner["OwnerID"].get()),
              owner["Name"].get(),
              owner["Address"].get()
          ), "Successfully updated owner")).pack(side="left", padx=5)

tk.Button(btn, text="Delete", width=12,
          command=lambda: safe_with_success(lambda: db.delete_owner(
              int(owner["OwnerID"].get())
          ), "Successfully deleted owner")).pack(side="left", padx=5)

tk.Button(oc, text="Back", command=lambda: show(frames["menu"])).pack()

#Vehicle
v = frames["vehicle"]
vc = tk.Frame(v, bg="#1e1e1e")
vc.pack(expand=True)

tk.Label(vc, text="VEHICLE", font=("Arial", 18, "bold"),
         fg="white", bg="#1e1e1e").pack()

veh = {}
form = tk.Frame(vc, bg="#1e1e1e")
form.pack()

for l in ["VIN", "Make", "Model", "Year", "Color", "OwnerID"]:
    row = tk.Frame(form, bg="#1e1e1e")
    row.pack(pady=3)
    tk.Label(row, text=l, fg="white", bg="#1e1e1e", width=12).pack(side="left")
    e = tk.Entry(row, width=30)
    e.pack(side="left")
    veh[l] = e

btn = tk.Frame(vc, bg="#1e1e1e")
btn.pack(pady=10)

tk.Button(btn, text="Add", width=12,
          command=lambda: safe_with_success(lambda: db.add_vehicle(
              veh["VIN"].get(), veh["Make"].get(), veh["Model"].get(),
              int(veh["Year"].get()), veh["Color"].get(),
              int(veh["OwnerID"].get())
          ), "Successfully added vehicle")).pack(side="left", padx=5)

tk.Button(btn, text="View", width=12,
          command=lambda: (
              clear_result(),
              display_table(db.get_all_vehicles(), ["VIN", "Make", "Model", "Year", "Color", "OwnerID"]),
              set_status("Viewed all vehicles")
          )).pack(side="left", padx=5)

tk.Button(btn, text="Update", width=12,
          command=lambda: safe_with_success(lambda: db.update_vehicle(
              veh["VIN"].get(), veh["Make"].get(), veh["Model"].get(),
              int(veh["Year"].get()), veh["Color"].get(),
              int(veh["OwnerID"].get())
          ), "Successfully updated vehicle")).pack(side="left", padx=5)

tk.Button(btn, text="Delete", width=12,
          command=lambda: safe_with_success(lambda: db.delete_vehicle(
              veh["VIN"].get()
          ), "Successfully deleted vehicle")).pack(side="left", padx=5)

tk.Button(vc, text="Back", command=lambda: show(frames["menu"])).pack()

#Driver
d = frames["driver"]
dc = tk.Frame(d, bg="#1e1e1e")
dc.pack(expand=True)

tk.Label(dc, text="DRIVER", font=("Arial", 18, "bold"),
         fg="white", bg="#1e1e1e").pack()

drv = {}
form = tk.Frame(dc, bg="#1e1e1e")
form.pack()

for l in ["DriverID", "Name", "License"]:
    row = tk.Frame(form, bg="#1e1e1e")
    row.pack(pady=3)
    tk.Label(row, text=l, fg="white", bg="#1e1e1e", width=12).pack(side="left")
    e = tk.Entry(row, width=30)
    e.pack(side="left")
    drv[l] = e

driver_phone_frame = tk.LabelFrame(dc, text="Driver Phones", fg="white", bg="#1e1e1e",
                                  bd=1, labelanchor="n", font=("Arial", 10, "bold"))
driver_phone_frame.pack(pady=10, fill="x", padx=10)

driver_phone = tk.Entry(driver_phone_frame, width=25)
row = tk.Frame(driver_phone_frame, bg="#1e1e1e")
row.pack(pady=5)
tk.Label(row, text="Phone", fg="white", bg="#1e1e1e", width=12).pack(side="left")
driver_phone.pack(side="left")

tk.Button(driver_phone_frame, text="Add Phone",
          command=lambda: safe_with_success(lambda: db.add_driver_phone(
              int(drv["DriverID"].get()),
              driver_phone.get()
          ), "Successfully added driver phone")).pack(side="left", padx=5, pady=5)

tk.Button(driver_phone_frame, text="View Phones",
          command=lambda: (
              clear_result(),
              display_table(db.get_driver_phones(int(drv["DriverID"].get())), ["DriverID", "PhoneNumber"]),
              set_status("Viewed driver phones")
          )).pack(side="left", padx=5, pady=5)

tk.Button(driver_phone_frame, text="Delete Phone",
          command=lambda: safe_with_success(lambda: db.delete_driver_phone(
              int(drv["DriverID"].get()),
              driver_phone.get()
          ), "Successfully deleted driver phone")).pack(side="left", padx=5, pady=5)

auth_frame = tk.LabelFrame(dc, text="Driver Authorization", fg="white", bg="#1e1e1e",
                           bd=1, labelanchor="n", font=("Arial", 10, "bold"))
auth_frame.pack(pady=10, fill="x", padx=10)

auth_vin = tk.Entry(auth_frame, width=25)
row = tk.Frame(auth_frame, bg="#1e1e1e")
row.pack(pady=5)
tk.Label(row, text="VIN", fg="white", bg="#1e1e1e", width=12).pack(side="left")
auth_vin.pack(side="left")

tk.Button(auth_frame, text="Authorize Driver",
          command=lambda: safe_with_success(lambda: db.authorize_driver(
              int(drv["DriverID"].get()),
              auth_vin.get()
          ), "Successfully authorized driver")).pack(side="left", padx=5, pady=5)

tk.Button(auth_frame, text="View Authorizations",
          command=lambda: (
              clear_result(),
              display_table(db.get_authorizations(), ["DriverID", "VIN"]),
              set_status("Viewed authorizations")
          )).pack(side="left", padx=5, pady=5)

tk.Button(dc, text="Add",
          command=lambda: safe_with_success(lambda: db.add_driver(
              int(drv["DriverID"].get()),
              drv["Name"].get(),
              drv["License"].get()
          ), "Successfully added driver")).pack(side="left", padx=5)

tk.Button(dc, text="View",
          command=lambda: (
              clear_result(),
              display_table(db.get_all_drivers(), ["DriverID", "Name", "LicenseNumber"]),
              set_status("Viewed all drivers")
          )).pack(side="left", padx=5)

tk.Button(dc, text="Update",
          command=lambda: safe_with_success(lambda: db.update_driver(
              int(drv["DriverID"].get()),
              drv["Name"].get(),
              drv["License"].get()
          ), "Successfully updated driver")).pack(side="left", padx=5)

tk.Button(dc, text="Delete",
          command=lambda: safe_with_success(lambda: db.delete_driver(
              int(drv["DriverID"].get())
          ), "Successfully deleted driver")).pack(side="left", padx=5)

tk.Button(dc, text="Back", command=lambda: show(frames["menu"])).pack()

#Service center
sc = frames["service_center"]
sc_frame = tk.Frame(sc, bg="#1e1e1e")
sc_frame.pack(expand=True)

tk.Label(sc_frame, text="SERVICE CENTER", font=("Arial", 18, "bold"),
         fg="white", bg="#1e1e1e").pack()

service_center = {}
form = tk.Frame(sc_frame, bg="#1e1e1e")
form.pack()

for l in ["ServiceCenterID", "Name", "Address", "Phone"]:
    row = tk.Frame(form, bg="#1e1e1e")
    row.pack(pady=3)
    tk.Label(row, text=l, fg="white", bg="#1e1e1e", width=12).pack(side="left")
    e = tk.Entry(row, width=30)
    e.pack(side="left")
    service_center[l] = e

btn = tk.Frame(sc_frame, bg="#1e1e1e")
btn.pack(pady=10)

tk.Button(btn, text="Add", width=12,
          command=lambda: safe_with_success(lambda: db.add_service_center(
              int(service_center["ServiceCenterID"].get()),
              service_center["Name"].get(),
              service_center["Address"].get(),
              service_center["Phone"].get()
          ), "Successfully added service center")).pack(side="left", padx=5)

tk.Button(btn, text="View", width=12,
          command=lambda: (
              clear_result(),
              display_table(db.get_all_service_centers(), ["ServiceCenterID", "Name", "Address", "Phone"]),
              set_status("Viewed all service centers")
          )).pack(side="left", padx=5)

tk.Button(btn, text="Update", width=12,
          command=lambda: safe_with_success(lambda: db.update_service_center(
              int(service_center["ServiceCenterID"].get()),
              service_center["Name"].get(),
              service_center["Address"].get(),
              service_center["Phone"].get()
          ), "Successfully updated service center")).pack(side="left", padx=5)

tk.Button(btn, text="Delete", width=12,
          command=lambda: safe_with_success(lambda: db.delete_service_center(
              int(service_center["ServiceCenterID"].get())
          ), "Successfully deleted service center")).pack(side="left", padx=5)

tk.Button(sc_frame, text="Back", command=lambda: show(frames["menu"])).pack()

#Insurance
ins = frames["insurance"]
ins_frame = tk.Frame(ins, bg="#1e1e1e")
ins_frame.pack(expand=True)

tk.Label(ins_frame, text="INSURANCE", font=("Arial", 18, "bold"),
         fg="white", bg="#1e1e1e").pack()

insurance = {}
form = tk.Frame(ins_frame, bg="#1e1e1e")
form.pack()

field_labels = {
    "PolicyNumber": "PolicyNumber",
    "Provider": "Provider",
    "StartDate": "StartDate (YYYY-MM-DD)",
    "EndDate": "EndDate (YYYY-MM-DD)",
    "CoverageType": "CoverageType",
    "VIN": "VIN"
}
for l in ["PolicyNumber", "Provider", "StartDate", "EndDate", "CoverageType", "VIN"]:
    row = tk.Frame(form, bg="#1e1e1e")
    row.pack(pady=3)
    tk.Label(row, text=field_labels[l], fg="white", bg="#1e1e1e", width=18, anchor="w").pack(side="left")
    e = tk.Entry(row, width=30)
    e.pack(side="left")
    insurance[l] = e

btn = tk.Frame(ins_frame, bg="#1e1e1e")
btn.pack(pady=10)

tk.Button(btn, text="Add", width=12,
          command=lambda: safe_with_success(lambda: db.add_insurance(
              insurance["PolicyNumber"].get(),
              insurance["Provider"].get(),
              insurance["StartDate"].get(),
              insurance["EndDate"].get(),
              insurance["CoverageType"].get(),
              insurance["VIN"].get()
          ), "Successfully added insurance policy")).pack(side="left", padx=5)

tk.Button(btn, text="View", width=12,
          command=lambda: (
              clear_result(),
              display_table(db.get_all_insurance(), ["PolicyNumber", "Provider", "StartDate", "EndDate", "CoverageType", "VIN"]),
              set_status("Viewed all insurance policies")
          )).pack(side="left", padx=5)

tk.Button(btn, text="Update", width=12,
          command=lambda: safe_with_success(lambda: db.update_insurance(
              insurance["PolicyNumber"].get(),
              insurance["Provider"].get(),
              insurance["StartDate"].get(),
              insurance["EndDate"].get(),
              insurance["CoverageType"].get(),
              insurance["VIN"].get()
          ), "Successfully updated insurance policy")).pack(side="left", padx=5)

tk.Button(btn, text="Delete", width=12,
          command=lambda: safe_with_success(lambda: db.delete_insurance(
              insurance["PolicyNumber"].get()
          ), "Successfully deleted insurance policy")).pack(side="left", padx=5)

tk.Button(ins_frame, text="Back", command=lambda: show(frames["menu"])).pack()

#Maintenance
m = frames["maintenance"]
mc = tk.Frame(m, bg="#1e1e1e")
mc.pack(expand=True)

tk.Label(mc, text="MAINTENANCE", font=("Arial", 18, "bold"),
         fg="white", bg="#1e1e1e").pack()

mnt = {}
form = tk.Frame(mc, bg="#1e1e1e")
form.pack()

for l in ["VIN", "Record#", "Date", "Service", "Cost", "Mileage", "Notes", "CenterID"]:
    row = tk.Frame(form, bg="#1e1e1e")
    row.pack(pady=3)
    tk.Label(row, text=l, fg="white", bg="#1e1e1e", width=12).pack(side="left")
    e = tk.Entry(row, width=30)
    e.pack(side="left")
    mnt[l] = e


def view_maintenance():
    clear_result()

    vin = mnt["VIN"].get().strip()

    if vin == "":
        rows = db.get_all_maintenance()
    else:
        rows = db.get_maintenance(vin)

    display_table(
        rows,
        ["VIN", "RecordNumber", "Date", "ServiceType", "Cost", "Mileage", "Notes", "ServiceCenterID"]
    )

    set_status("Viewed maintenance records")


button_row = tk.Frame(mc, bg="#1e1e1e")
button_row.pack(pady=10)

tk.Button(button_row, text="Add",
          command=lambda: safe_with_success(lambda: db.add_maintenance(
              mnt["VIN"].get(),
              int(mnt["Record#"].get()),
              mnt["Date"].get(),
              mnt["Service"].get(),
              float(mnt["Cost"].get()),
              int(mnt["Mileage"].get()),
              mnt["Notes"].get(),
              int(mnt["CenterID"].get())
          ), "Successfully added maintenance record")).pack(side="left", padx=5)

tk.Button(button_row, text="View",
          command=view_maintenance).pack(side="left", padx=5)

tk.Button(button_row, text="Update",
          command=lambda: safe_with_success(lambda: db.update_maintenance(
              mnt["VIN"].get(),
              int(mnt["Record#"].get()),
              mnt["Date"].get(),
              mnt["Service"].get(),
              float(mnt["Cost"].get()),
              int(mnt["Mileage"].get()),
              mnt["Notes"].get(),
              int(mnt["CenterID"].get())
          ), "Successfully updated maintenance record")).pack(side="left", padx=5)

tk.Button(button_row, text="Delete",
          command=lambda: safe_with_success(lambda: db.delete_maintenance(
              mnt["VIN"].get(),
              int(mnt["Record#"].get())
          ), "Successfully deleted maintenance record")).pack(side="left", padx=5)

tk.Button(button_row, text="Back",
          command=lambda: show(frames["menu"])).pack(side="left", padx=5)

#Search
s = frames["search"]
sc = tk.Frame(s, bg="#1e1e1e")
sc.pack(expand=True)

tk.Label(sc, text="SEARCH", font=("Arial", 18, "bold"),
         fg="white", bg="#1e1e1e").pack(pady=(10, 20))

# Search type selector
search_type_frame = tk.Frame(sc, bg="#1e1e1e")
search_type_frame.pack(pady=5)

tk.Label(search_type_frame, text="Search in:", fg="white", bg="#1e1e1e", width=12).pack(side="left", padx=5)

search_type = tk.StringVar(value="owner")
search_options = [
    ("Owner", "owner"),
    ("Vehicle", "vehicle"),
    ("Driver", "driver"),
    ("Maintenance", "maintenance"),
    ("Service Center", "service_center"),
    ("Insurance", "insurance")
]

for text, value in search_options:
    tk.Radiobutton(search_type_frame, text=text, variable=search_type, value=value,
                   fg="white", bg="#1e1e1e", selectcolor="#444444").pack(side="left", padx=5)

# Search input
search_input_frame = tk.Frame(sc, bg="#1e1e1e")
search_input_frame.pack(pady=10)

tk.Label(search_input_frame, text="Search term:", fg="white", bg="#1e1e1e", width=12).pack(side="left", padx=5)

search_term = tk.Entry(search_input_frame, width=40)
search_term.pack(side="left", padx=5)

def perform_search():
    term = search_term.get()
    if not term:
        set_status("ERROR: Please enter a search term")
        return
    
    try:
        search_in = search_type.get()
        
        if search_in == "owner":
            results = db.search_owners(term)
            columns = ["OwnerID", "Name", "Address"]
        elif search_in == "vehicle":
            results = db.search_vehicles(term)
            columns = ["VIN", "Make", "Model", "Year", "Color", "OwnerID"]
        elif search_in == "driver":
            results = db.search_drivers(term)
            columns = ["DriverID", "Name", "LicenseNumber"]
        elif search_in == "maintenance":
            results = db.search_maintenance(term)
            columns = ["VIN", "RecordNumber", "Date", "ServiceType", "Cost", "Mileage", "Notes", "ServiceCenterID"]
        elif search_in == "service_center":
            results = db.search_service_centers(term)
            columns = ["ServiceCenterID", "Name", "Address", "Phone"]
        elif search_in == "insurance":
            results = db.search_insurance(term)
            columns = ["PolicyNumber", "Provider", "StartDate", "EndDate", "CoverageType", "VIN"]
        
        clear_result()
        display_table(results, columns)
        set_status(f"Found {len(results)} result(s) for '{term}' in {search_in.replace('_', ' ').title()}")
    except Exception as e:
        set_status(f"ERROR: {e}")

# Search button
search_btn_frame = tk.Frame(sc, bg="#1e1e1e")
search_btn_frame.pack(pady=10)

tk.Button(search_btn_frame, text="Search", width=15,
          command=perform_search).pack(side="left", padx=5)

tk.Button(search_btn_frame, text="Clear", width=15,
          command=lambda: (search_term.delete(0, tk.END), clear_result())).pack(side="left", padx=5)

tk.Button(sc, text="Back", command=lambda: show(frames["menu"])).pack()

#Help
h = frames["help"]
hc = tk.Frame(h, bg="#1e1e1e")
hc.pack(fill="both", expand=True, padx=20, pady=20)

help_canvas = tk.Canvas(hc, bg="#1e1e1e", highlightthickness=0)
help_scrollbar = tk.Scrollbar(hc, orient="vertical", command=help_canvas.yview)
help_scrollbar.pack(side="right", fill="y")
help_canvas.pack(side="left", fill="both", expand=True)

help_frame_inner = tk.Frame(help_canvas, bg="#1e1e1e")
help_canvas.create_window((0, 0), window=help_frame_inner, anchor="nw")
help_canvas.config(yscrollcommand=help_scrollbar.set)

help_text = """HOW TO FULLY ADD AND CHECK MAINTENANCE

Step 1: Create Owner & Vehicle (Prerequisites)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Go to OWNER screen
   • OwnerID: integer (e.g., 1)
   • Name: owner name
   • Address: owner address
   • Click "Add"

2. Go to VEHICLE screen
   • VIN: vehicle identification (e.g., DEMO0000000000001)
   • Make: vehicle make
   • Model: vehicle model
   • Year: year (e.g., 2012)
   • Color: vehicle color
   • OwnerID: the owner ID from step 1
   • Click "Add"


Step 2: Create Service Center
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Go to SERVICE CENTER screen
   • ServiceCenterID: integer (e.g., 1)
   • Name: center name (e.g., "Auto Care")
   • Address: center address
   • Phone: center phone
   • Click "Add"

Note: Service Center is a separate record used only for maintenance entries. You do not need a service center to add a vehicle, but you do need one to attach to a maintenance record.


Step 3: Create Insurance Policy
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Go to INSURANCE screen
   • PolicyNumber: unique policy ID (e.g., "POL123")
   • Provider: insurance company name
   • StartDate: policy start date (YYYY-MM-DD)
   • EndDate: policy end date (YYYY-MM-DD)
   • CoverageType: coverage description
   • VIN: existing vehicle VIN from step 1
   • Click "Add"

Note: Insurance records are linked to a vehicle by VIN. You must add the vehicle first before creating insurance for it.


Step 4: Add Maintenance Record
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Go to MAINTENANCE screen
   • VIN: the vehicle VIN from step 1
   • Record#: record number (e.g., 1)
   • Date: date in format YYYY-MM-DD (e.g., 2026-05-01)
   • Service: service type (e.g., "Oil Change")
   • Cost: cost as decimal (e.g., 49.99)
   • Mileage: mileage as integer (e.g., 12000)
   • Notes: any notes
   • CenterID: service center ID from step 2
   • Click "Add"


Step 5: View Maintenance Records
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Go to MAINTENANCE screen
   • Enter the VIN to view one vehicle, or leave it blank to view all records
   • Click "View"
   • Maintenance records will appear in the output table below


Step 6: Using the Search Function
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

The Search feature allows you to find records across the database:

1. Go to SEARCH screen from the main menu

2. Select what to search in:
   • Owner - search by ID, name, or address
   • Vehicle - search by VIN, make, model, or color
   • Driver - search by ID, name, or license number
   • Maintenance - search by VIN, service type, or notes
   • Service Center - search by ID, name, address, or phone
   • Insurance - search by policy number, provider, VIN, or coverage type

3. Enter a search term in the text field
   (Examples: "Honda", "John", "oil change", "ABC123")

4. Click "Search" to find all matching results

5. Results appear in the output table below with match count

6. Click "Clear" to reset the search field and results
"""

help_label = tk.Label(help_frame_inner, text=help_text, justify="left",
                      fg="white", bg="#1e1e1e", font=("Consolas", 10))
help_label.pack(fill="both", expand=True, pady=10)

help_frame_inner.update_idletasks()
help_canvas.config(scrollregion=help_canvas.bbox("all"))

tk.Button(h, text="Back", command=lambda: show(frames["menu"])).pack(pady=10)

#Start
show(frames["menu"])
root.mainloop()