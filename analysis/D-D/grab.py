import sys,subprocess,glob; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
import edk
for i in sys.argv[1:]:
    if glob.glob(edk.R+f"txt/{i}_*.txt"): continue
    for a in edk.atts(i):
        o=edk.R+f"pdf/{i}_{a['attachmentId']}.pdf"; subprocess.run(["curl","-sL","--max-time","150","-o",o,edk.url(a)]); subprocess.run(["pdftotext","-layout",o,edk.R+f"txt/{i}_{a['attachmentId']}.txt"])
