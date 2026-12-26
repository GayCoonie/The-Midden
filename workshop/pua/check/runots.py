import ots,sys,glob
for x in sys.argv[1:]:
    for p in sorted(glob.glob(f'/home/claude/{x}/family/*.[to]tf')):
        r=ots.sanitize(p,'/tmp/ots_out.bin',capture_output=True); print('OK ' if r.returncode==0 else 'BAD',p.split('/')[-1],(r.stderr or b'')[:200] if r.returncode else '',flush=True)
