import tkinter as tk
from tkinter import ttk, messagebox
import nmap
import sys

class NmapGUI:
    def __init__(self, master):
        self.master = master
        self.master.title("Nmap GUI")

        # Nmap scan options
        self.scan_options = ["-sS", "-sT", "-sU", "-sV", "-A"]

        # GUI Elements
        tk.Label(self.master, text="Enter Target IP or Hostname:").pack(pady=10)
        self.entry_target = tk.Entry(self.master, width=50)
        self.entry_target.pack(pady=5)

        tk.Label(self.master, text="Select Scan Type:").pack(pady=10)
        self.scan_type = ttk.Combobox(self.master, values=self.scan_options, width=10)
        self.scan_type.current(0)  # Set default selection
        self.scan_type.pack(pady=5)

        self.scan_button = tk.Button(self.master, text="Scan", command=self.perform_scan)
        self.scan_button.pack(pady=20)

        tk.Label(self.master, text="Scan Result:").pack(pady=10)
        self.result_text = tk.Text(self.master, height=10, width=70)
        self.result_text.pack(pady=5)
        self.result_text.config(state=tk.DISABLED)  # Make the text widget read-only

        # Check if nmap is installed
        if not self.check_nmap_installed():
            messagebox.showerror("Nmap Not Found", "Nmap is not installed. Please install Nmap manually from https://nmap.org/download.html.")

    def check_nmap_installed(self):
        try:
            # Attempt to create PortScanner object
            nmap.PortScanner()
            return True
        except nmap.nmap.PortScannerError as e:
            return False

    def perform_scan(self):
        target = self.entry_target.get().strip()
        if not target:
            messagebox.showerror("Error", "Please enter a target IP or hostname.")
            return

        scan_option = self.scan_options[self.scan_type.current()]
        nm = nmap.PortScanner()

        try:
            nm.scan(hosts=target, arguments=scan_option)
            scan_result = nm.get_nmap_last_output()  # Retrieve the full command-line output
            self.result_text.config(state=tk.NORMAL)
            self.result_text.delete('1.0', tk.END)  # Clear previous content
            self.result_text.insert(tk.END, scan_result)  # Insert new scan result
            self.result_text.config(state=tk.DISABLED)  # Make the text widget read-only again
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = NmapGUI(root)
    root.mainloop()