import os
import subprocess

folder = "models"
proteins = ["thrombin", "protease", "kinase"]

for name in proteins:
    pdb = f"{folder}/{name}.pdb"
    pdbqt = f"{folder}/{name}.pdbqt"
    cmd = ["obabel", pdb, "-xr", "-O", pdbqt]
    print(f"Converting {pdb} → {pdbqt}")
    subprocess.run(cmd)

print("✔ Conversion Completed")
