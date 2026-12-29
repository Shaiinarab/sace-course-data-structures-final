import tkinter as tk
from tkinter import messagebox, ttk

from errors import EmptyQueueError, EmptyStackError
from queue_system import PrintQueueManager
from stack_system import BrowserBackSimulator


class QueueStackGUI(tk.Tk):
    """Accessible, keyboard-friendly GUI for the queue and stack simulation."""

    def __init__(self) -> None:
        super().__init__()
        self.title("Queue & Stack Lab")
        self.geometry("820x620")
        self.minsize(680, 520)

        self.pqm = PrintQueueManager()
        self.browser = BrowserBackSimulator()

        self._build_ui()
        self._refresh_state()
        self.filename_entry.focus_set()

        self.bind("<Control-Return>", self._on_print_shortcut)
        self.bind("<Control-b>", self._on_back_shortcut)

    def _build_ui(self) -> None:
        style = ttk.Style(self)
        style.configure("Title.TLabel", font=("TkDefaultFont", 17, "bold"))
        style.configure("Muted.TLabel", foreground="#666666")

        root = ttk.Frame(self, padding=20)
        root.pack(fill=tk.BOTH, expand=True)
        root.columnconfigure(0, weight=1)
        root.rowconfigure(3, weight=1)

        ttk.Label(root, text="Queue & Stack Lab", style="Title.TLabel").grid(
            row=0, column=0, sticky="w"
        )
        ttk.Label(
            root,
            text="A small, observable simulation of FIFO print jobs and LIFO browser history.",
            wraplength=760,
        ).grid(row=1, column=0, sticky="w", pady=(4, 16))

        panels = ttk.Frame(root)
        panels.grid(row=2, column=0, sticky="new")
        panels.columnconfigure(0, weight=1)
        panels.columnconfigure(1, weight=1)

        queue_frame = ttk.LabelFrame(panels, text="Print queue · FIFO", padding=14)
        queue_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        queue_frame.columnconfigure(1, weight=1)

        ttk.Label(queue_frame, text="Filename").grid(row=0, column=0, sticky="w", pady=5)
        self.filename_entry = ttk.Entry(queue_frame)
        self.filename_entry.grid(row=0, column=1, sticky="ew", pady=5)

        ttk.Label(queue_frame, text="Pages").grid(row=1, column=0, sticky="w", pady=5)
        self.pages_entry = ttk.Entry(queue_frame, width=10)
        self.pages_entry.grid(row=1, column=1, sticky="w", pady=5)

        queue_actions = ttk.Frame(queue_frame)
        queue_actions.grid(row=2, column=0, columnspan=2, sticky="w", pady=(10, 4))
        ttk.Button(queue_actions, text="Add job", command=self.handle_print).pack(side=tk.LEFT)
        ttk.Button(queue_actions, text="Process next", command=self.handle_process).pack(
            side=tk.LEFT, padx=(8, 0)
        )

        self.queue_state = tk.StringVar()
        ttk.Label(queue_frame, textvariable=self.queue_state).grid(
            row=3, column=0, columnspan=2, sticky="w", pady=(8, 0)
        )

        browser_frame = ttk.LabelFrame(panels, text="Browser history · LIFO", padding=14)
        browser_frame.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
        browser_frame.columnconfigure(1, weight=1)

        ttk.Label(browser_frame, text="URL").grid(row=0, column=0, sticky="w", pady=5)
        self.url_entry = ttk.Entry(browser_frame)
        self.url_entry.grid(row=0, column=1, sticky="ew", pady=5)

        ttk.Label(browser_frame, text="Title").grid(row=1, column=0, sticky="w", pady=5)
        self.title_entry = ttk.Entry(browser_frame)
        self.title_entry.grid(row=1, column=1, sticky="ew", pady=5)

        browser_actions = ttk.Frame(browser_frame)
        browser_actions.grid(row=2, column=0, columnspan=2, sticky="w", pady=(10, 4))
        ttk.Button(browser_actions, text="Open page", command=self.handle_open).pack(side=tk.LEFT)
        ttk.Button(browser_actions, text="Back", command=self.handle_back).pack(
            side=tk.LEFT, padx=(8, 0)
        )

        self.browser_state = tk.StringVar()
        ttk.Label(browser_frame, textvariable=self.browser_state, wraplength=330).grid(
            row=3, column=0, columnspan=2, sticky="w", pady=(8, 0)
        )

        activity = ttk.LabelFrame(root, text="Activity log", padding=10)
        activity.grid(row=3, column=0, sticky="nsew", pady=(16, 0))
        activity.columnconfigure(0, weight=1)
        activity.rowconfigure(0, weight=1)

        self.output_text = tk.Text(activity, height=10, wrap=tk.WORD, state=tk.DISABLED)
        self.output_text.grid(row=0, column=0, sticky="nsew")
        scrollbar = ttk.Scrollbar(activity, orient=tk.VERTICAL, command=self.output_text.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.output_text.configure(yscrollcommand=scrollbar.set)

        ttk.Label(
            root,
            text="Simulation only: no files are printed and no network requests are made.",
            style="Muted.TLabel",
        ).grid(row=4, column=0, sticky="w", pady=(10, 0))

    def _log(self, message: str) -> None:
        self.output_text.configure(state=tk.NORMAL)
        self.output_text.insert(tk.END, message + "\n")
        self.output_text.see(tk.END)
        self.output_text.configure(state=tk.DISABLED)

    def _refresh_state(self) -> None:
        count = self.pqm.pending_count
        self.queue_state.set(f"{count} pending job(s)")

        current = self.browser.current_page
        if current is None:
            current_label = "No page open"
        else:
            current_label = current.display_name()
        self.browser_state.set(
            f"History depth: {self.browser.history_depth} · Current: {current_label}"
        )

    def handle_print(self) -> None:
        filename = self.filename_entry.get().strip()
        pages_text = self.pages_entry.get().strip()
        if not pages_text.isdecimal():
            messagebox.showerror("Invalid print job", "Pages must be a positive whole number.")
            return
        try:
            pages = int(pages_text)
            message = self.pqm.submit_print(filename, pages)
        except ValueError as exc:
            messagebox.showerror("Invalid print job", str(exc))
            return

        self._log(message)
        self.filename_entry.delete(0, tk.END)
        self.pages_entry.delete(0, tk.END)
        self.filename_entry.focus_set()
        self._refresh_state()

    def handle_process(self) -> None:
        try:
            message = self.pqm.process_next()
        except EmptyQueueError as exc:
            messagebox.showinfo("Queue is empty", str(exc))
            return
        self._log(message)
        self._refresh_state()

    def handle_open(self) -> None:
        url = self.url_entry.get().strip()
        title = self.title_entry.get().strip() or None
        try:
            message = self.browser.open(url, title)
        except ValueError as exc:
            messagebox.showerror("Invalid page", str(exc))
            return

        self._log(message)
        self.url_entry.delete(0, tk.END)
        self.title_entry.delete(0, tk.END)
        self.url_entry.focus_set()
        self._refresh_state()

    def handle_back(self) -> None:
        try:
            message = self.browser.back()
        except EmptyStackError as exc:
            messagebox.showinfo("No previous page", str(exc))
            return
        self._log(message)
        self._refresh_state()

    def _on_print_shortcut(self, _event: tk.Event) -> str:
        self.handle_print()
        return "break"

    def _on_back_shortcut(self, _event: tk.Event) -> str:
        self.handle_back()
        return "break"


if __name__ == "__main__":
    QueueStackGUI().mainloop()
