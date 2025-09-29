import tkinter as tk
from tkinter import messagebox
import win32print
import win32api

def get_printers():
    printers = [p[2] for p in win32print.EnumPrinters(win32print.PRINTER_ENUM_LOCAL | win32print.PRINTER_ENUM_CONNECTIONS)]
    return printers

def load_jobs():
    listbox_jobs.delete(0, tk.END)
    printer_name = printer_var.get()
    if not printer_name:
        return

    handle = win32print.OpenPrinter(printer_name)
    try:
        jobs = win32print.EnumJobs(handle, 0, -1, 1)
        for job in jobs:
            job_id = job["JobId"]
            doc = job["pDocument"]
            user = job["pUserName"]
            status = job["Status"]
            listbox_jobs.insert(tk.END, f"ID:{job_id} | {doc} | {user} | {status}")
    finally:
        win32print.ClosePrinter(handle)

def cancel_job():
    selection = listbox_jobs.curselection()
    if not selection:
        messagebox.showwarning("Warning", "กรุณาเลือกงานที่ต้องการยกเลิก")
        return

    printer_name = printer_var.get()
    handle = win32print.OpenPrinter(printer_name)

    try:
        jobs = win32print.EnumJobs(handle, 0, -1, 1)
        for idx in selection:
            job_str = listbox_jobs.get(idx)
            job_id = int(job_str.split("|")[0].replace("ID:", "").strip())
            try:
                win32print.SetJob(handle, job_id, 0, None, win32print.JOB_CONTROL_CANCEL)
                messagebox.showinfo("สำเร็จ", f"ยกเลิกงานพิมพ์ ID {job_id} แล้ว")
            except Exception as e:
                messagebox.showerror("Error", f"ยกเลิกไม่ได้: {e}")
    finally:
        win32print.ClosePrinter(handle)

    load_jobs()  # refresh jobs


# ---------------- UI ----------------
root = tk.Tk()
root.title("Cancel Print Jobs")

# Printer dropdown
printer_var = tk.StringVar()
printers = get_printers()
if printers:
    printer_var.set(printers[0])

tk.Label(root, text="เลือก Printer:").pack(pady=5)
printer_menu = tk.OptionMenu(root, printer_var, *printers)
printer_menu.pack(pady=5)

btn_load = tk.Button(root, text="โหลดงานพิมพ์", command=load_jobs)
btn_load.pack(pady=5)

listbox_jobs = tk.Listbox(root, width=80, height=15, selectmode=tk.MULTIPLE)
listbox_jobs.pack(pady=10)

btn_cancel = tk.Button(root, text="ยกเลิกงานที่เลือก", command=cancel_job)
btn_cancel.pack(pady=5)

root.mainloop()
