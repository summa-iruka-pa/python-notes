
# 🔹 **What is a Virtual Environment?**

* A **virtual environment (venv)** is an isolated Python environment.
* Each project can have its own dependencies (packages, versions) **without conflicting** with other projects.
* Helps avoid **“dependency hell”** (when two projects require different versions of the same library).

---

# 🔹 **Creating and Using Virtual Environments**

### 1. Create a virtual environment

```bash
python -m venv myenv
```

👉 Creates a folder `myenv/` containing a local Python setup.

---

### 2. Activate the virtual environment

* **Windows (cmd):**

```bash
myenv\Scripts\activate
```

* **Linux / macOS:**

```bash
source myenv/bin/activate
```

✅ You’ll see `(myenv)` prefix in terminal → means venv is active.

---

### 3. Deactivate environment

```bash
deactivate
```

---

# 🔹 **pip – Python Package Installer**

* **pip** is used to install, upgrade, and remove Python packages.
* Installed automatically with Python (from 3.4+).

---

### Common pip commands

| Command                         | Purpose                                        |
| ------------------------------- | ---------------------------------------------- |
| `pip --version`                 | Check pip version                              |
| `pip list`                      | Show installed packages                        |
| `pip install package_name`      | Install package                                |
| `pip install package==1.2.3`    | Install specific version                       |
| `pip install --upgrade package` | Upgrade package                                |
| `pip uninstall package`         | Remove package                                 |
| `pip show package`              | Package details                                |
| `pip freeze`                    | List installed packages (for requirements.txt) |

---

# 🔹 **requirements.txt**

* File to track project dependencies.
* Generate:

```bash
pip freeze > requirements.txt
```

* Install from file:

```bash
pip install -r requirements.txt
```

---

# 🔹 **Real-World Workflow**

1. Create project folder → `my_project/`
2. Create venv → `python -m venv venv`
3. Activate venv
4. Install needed packages → `pip install flask numpy pandas`
5. Save dependencies → `pip freeze > requirements.txt`
6. Share project → others run `pip install -r requirements.txt`

---

# ✨ Summary

* **Virtual Environment (`venv`)** → isolated Python setup per project.
* **pip** → package manager (install, upgrade, remove libraries).
* **requirements.txt** → ensures same dependencies across machines.

