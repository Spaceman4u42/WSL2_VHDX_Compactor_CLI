def main():
 import glob,os,json
 p=glob.glob(os.path.expanduser("~/AppData/Local/Packages/*/LocalState/ext4.vhdx"))
 print(json.dumps(dict(vhdx=p,sizes_gb=tuple(round(os.path.getsize(x)/1e9,2) for x in p)),indent=2))
if __name__=="__main__": main()
