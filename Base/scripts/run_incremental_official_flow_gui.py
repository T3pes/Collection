import argparse
import subprocess
import sys
import threading
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


SCRIPT_NAME = "run_incremental_official_flow.py"
SCOPE_LABEL_TO_VALUE = {
    "Tutte le carte": "all",
    "Promo": "promo",
    "Set 1 - prima edizione": "set1_ed1",
    "Set 1 - seconda edizione": "set1_ed2",
    "Set 2 - prima edizione": "set2_ed1",
}


def resolve_defaults():
    repo_base = Path(__file__).resolve().parents[2]
    base_dir = repo_base / "Base"
    images_dir = base_dir / "images" / "official_gallery"
    return {
        "repo_base": repo_base,
        "script_path": Path(__file__).resolve().parent / SCRIPT_NAME,
        "existing_csv": base_dir / "cards_v2.csv",
        "images_dir": images_dir,
        "output_csv": base_dir / "cards_official_new_only.csv",
        "manifest_new": images_dir / "manifest_new.csv",
    }


def build_command(values: dict) -> list[str]:
    cmd = [sys.executable, str(values["script_path"])]

    if values.get("lang"):
        cmd += ["--lang", values["lang"]]
    if values.get("scope"):
        cmd += ["--scope", values["scope"]]
    if values.get("existing_csv"):
        cmd += ["--existing-csv", values["existing_csv"]]
    if values.get("images_dir"):
        cmd += ["--images-dir", values["images_dir"]]
    if values.get("output_csv"):
        cmd += ["--output-csv", values["output_csv"]]
    if values.get("manifest_new"):
        cmd += ["--manifest-new", values["manifest_new"]]

    limit = (values.get("limit") or "").strip()
    if limit:
        cmd += ["--limit", limit]

    if values.get("dry_run"):
        cmd.append("--dry-run")

    return cmd


def run_self_test() -> int:
    defaults = resolve_defaults()
    values = {
        "script_path": str(defaults["script_path"]),
        "lang": "en",
        "scope": "all",
        "existing_csv": str(defaults["existing_csv"]),
        "images_dir": str(defaults["images_dir"]),
        "output_csv": str(defaults["output_csv"]),
        "manifest_new": str(defaults["manifest_new"]),
        "limit": "3",
        "dry_run": True,
    }
    cmd = build_command(values)
    print("Running:")
    print(" ".join(f'"{c}"' if " " in c else c for c in cmd))
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.stdout:
        print(proc.stdout.strip())
    if proc.stderr:
        print(proc.stderr.strip())
    return proc.returncode


class App:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Naruto Mythos - Incremental Official Flow")
        self.root.geometry("980x700")

        defaults = resolve_defaults()
        self.script_path = defaults["script_path"]

        self.lang_var = tk.StringVar(value="en")
        self.scope_label_var = tk.StringVar(value="Tutte le carte")
        self.existing_csv_var = tk.StringVar(value=str(defaults["existing_csv"]))
        self.images_dir_var = tk.StringVar(value=str(defaults["images_dir"]))
        self.output_csv_var = tk.StringVar(value=str(defaults["output_csv"]))
        self.manifest_new_var = tk.StringVar(value=str(defaults["manifest_new"]))
        self.limit_var = tk.StringVar(value="")
        self.dry_run_var = tk.BooleanVar(value=True)

        self.running = False
        self.current_process = None

        self._build_ui()

    def _build_ui(self):
        frame = ttk.Frame(self.root, padding=12)
        frame.pack(fill=tk.BOTH, expand=True)

        title = ttk.Label(
            frame,
            text="Flusso incrementale (solo nuovi file) - nessuna modifica diretta su Supabase",
            font=("Segoe UI", 11, "bold"),
        )
        title.grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 10))

        self._path_row(frame, 1, "CSV baseline esistente", self.existing_csv_var, file_mode=True)
        self._path_row(frame, 2, "Cartella immagini", self.images_dir_var, dir_mode=True)
        self._path_row(frame, 3, "CSV output (nuove righe)", self.output_csv_var, save_mode=True)
        self._path_row(frame, 4, "Manifest output (nuove immagini)", self.manifest_new_var, save_mode=True)

        ttk.Label(frame, text="Lingua API").grid(row=5, column=0, sticky="w", pady=(10, 0))
        lang_combo = ttk.Combobox(frame, textvariable=self.lang_var, values=["en", "it", "all"], state="readonly", width=12)
        lang_combo.grid(row=5, column=1, sticky="w", pady=(10, 0))

        ttk.Label(frame, text="Selezione ufficiale").grid(row=6, column=0, sticky="w", pady=(8, 0))
        scope_combo = ttk.Combobox(
            frame,
            textvariable=self.scope_label_var,
            values=list(SCOPE_LABEL_TO_VALUE.keys()),
            state="readonly",
            width=28,
        )
        scope_combo.grid(row=6, column=1, sticky="w", pady=(8, 0))

        ttk.Label(frame, text="Limite nuove carte (opzionale)").grid(row=6, column=2, sticky="e", pady=(8, 0))
        ttk.Entry(frame, textvariable=self.limit_var, width=12).grid(row=6, column=3, sticky="w", pady=(8, 0))

        dry = ttk.Checkbutton(frame, text="Dry-run (nessun download, solo simulazione)", variable=self.dry_run_var)
        dry.grid(row=7, column=0, columnspan=4, sticky="w", pady=(8, 0))

        button_row = ttk.Frame(frame)
        button_row.grid(row=8, column=0, columnspan=4, sticky="w", pady=(12, 8))

        self.run_btn = ttk.Button(button_row, text="Esegui flusso", command=self.run_flow)
        self.run_btn.pack(side=tk.LEFT)

        ttk.Button(button_row, text="Pulisci log", command=self.clear_log).pack(side=tk.LEFT, padx=(8, 0))
        ttk.Button(button_row, text="Apri cartella Base", command=self.open_base_folder).pack(side=tk.LEFT, padx=(8, 0))

        self.status_var = tk.StringVar(value="Pronto")
        ttk.Label(frame, textvariable=self.status_var).grid(row=9, column=0, columnspan=4, sticky="w", pady=(0, 6))

        self.log = tk.Text(frame, wrap="word", height=24)
        self.log.grid(row=10, column=0, columnspan=4, sticky="nsew")

        scroll = ttk.Scrollbar(frame, orient="vertical", command=self.log.yview)
        scroll.grid(row=10, column=4, sticky="ns")
        self.log.config(yscrollcommand=scroll.set)

        frame.columnconfigure(1, weight=1)
        frame.columnconfigure(3, weight=1)
        frame.rowconfigure(10, weight=1)

        self.append_log(f"Script target: {self.script_path}\n")

    def _path_row(self, parent, row, label, var, file_mode=False, dir_mode=False, save_mode=False):
        ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", pady=4)
        entry = ttk.Entry(parent, textvariable=var)
        entry.grid(row=row, column=1, columnspan=2, sticky="ew", pady=4, padx=(8, 8))

        def browse():
            current = Path(var.get()).parent if var.get() else Path.home()
            if file_mode:
                selected = filedialog.askopenfilename(initialdir=current)
            elif dir_mode:
                selected = filedialog.askdirectory(initialdir=current)
            elif save_mode:
                selected = filedialog.asksaveasfilename(initialdir=current, defaultextension=".csv")
            else:
                selected = ""
            if selected:
                var.set(selected)

        ttk.Button(parent, text="Sfoglia...", command=browse).grid(row=row, column=3, sticky="w", pady=4)

    def clear_log(self):
        self.log.delete("1.0", tk.END)

    def append_log(self, text: str):
        self.log.insert(tk.END, text)
        self.log.see(tk.END)

    def open_base_folder(self):
        base_folder = resolve_defaults()["repo_base"] / "Base"
        subprocess.Popen(["explorer", str(base_folder)])

    def validate_inputs(self) -> bool:
        if not self.script_path.exists():
            messagebox.showerror("Errore", f"Script non trovato:\n{self.script_path}")
            return False

        limit = self.limit_var.get().strip()
        if limit:
            if not limit.isdigit() or int(limit) <= 0:
                messagebox.showerror("Errore", "Il campo limite deve essere un numero intero > 0.")
                return False

        for path_str in [self.output_csv_var.get().strip(), self.manifest_new_var.get().strip()]:
            if not path_str:
                messagebox.showerror("Errore", "I percorsi di output non possono essere vuoti.")
                return False

        return True

    def run_flow(self):
        if self.running:
            return
        if not self.validate_inputs():
            return

        values = {
            "script_path": str(self.script_path),
            "lang": self.lang_var.get().strip(),
            "scope": SCOPE_LABEL_TO_VALUE.get(self.scope_label_var.get().strip(), "all"),
            "existing_csv": self.existing_csv_var.get().strip(),
            "images_dir": self.images_dir_var.get().strip(),
            "output_csv": self.output_csv_var.get().strip(),
            "manifest_new": self.manifest_new_var.get().strip(),
            "limit": self.limit_var.get().strip(),
            "dry_run": self.dry_run_var.get(),
        }
        cmd = build_command(values)

        self.running = True
        self.run_btn.config(state=tk.DISABLED)
        self.status_var.set("Esecuzione in corso...")
        self.append_log("\n=== Avvio esecuzione ===\n")
        self.append_log("Comando:\n")
        self.append_log(" ".join(f'"{c}"' if " " in c else c for c in cmd) + "\n\n")

        thread = threading.Thread(target=self._run_subprocess, args=(cmd,), daemon=True)
        thread.start()

    def _run_subprocess(self, cmd: list[str]):
        try:
            proc = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
            )
            self.current_process = proc

            assert proc.stdout is not None
            for line in proc.stdout:
                self.root.after(0, self.append_log, line)

            return_code = proc.wait()
            if return_code == 0:
                self.root.after(0, self._on_complete, True, "Esecuzione completata")
            else:
                self.root.after(0, self._on_complete, False, f"Terminato con codice {return_code}")
        except Exception as exc:
            self.root.after(0, self._on_complete, False, f"Errore: {exc}")

    def _on_complete(self, ok: bool, status: str):
        self.running = False
        self.current_process = None
        self.run_btn.config(state=tk.NORMAL)
        self.status_var.set(status)
        self.append_log("\n=== Fine esecuzione ===\n")
        if ok:
            messagebox.showinfo("Completato", "Flusso eseguito correttamente.")
        else:
            messagebox.showwarning("Attenzione", status)


def main() -> int:
    parser = argparse.ArgumentParser(add_help=True)
    parser.add_argument("--self-test", action="store_true", help="Esegue un test CLI rapido senza aprire la GUI")
    args, _ = parser.parse_known_args()

    if args.self_test:
        return run_self_test()

    root = tk.Tk()
    App(root)
    root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

