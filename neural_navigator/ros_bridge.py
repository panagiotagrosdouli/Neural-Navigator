import json,math
def integer(value,lo,hi):
    if type(value) is not int or not lo<=value<=hi: raise ValueError("integer outside supported range")
    return value
def number(value):
    if type(value) not in (int,float) or not math.isfinite(value): raise ValueError("finite number required")
    return float(value)
from .learned import Intent,resolve
from .guarded import ALLOWED
def evaluate(payload):
    size=tuple(integer(v,1,100) for v in payload["size"])
    if len(size)!=2: raise ValueError("two grid dimensions required")
    def cell(raw):
        if len(raw)!=2: raise ValueError("two coordinates required")
        return tuple(integer(v,0,size[i]-1) for i,v in enumerate(raw))
    raw=payload["landmarks"]
    if not isinstance(raw,list) or not 1<=len(raw)<=100: raise ValueError("invalid landmarks")
    landmarks=[]
    for name,p in raw:
        if not isinstance(name,str) or not name.strip(): raise ValueError("invalid landmark name")
        landmarks.append((name.lower().strip(),cell(p)))
    cmd=" ".join(payload["command"].lower().strip().split())
    matched=[name for name,_ in landmarks if cmd.endswith(" "+name)]
    if len(matched)!=1: raise ValueError("unknown or ambiguous landmark")
    prefix=cmd[:-len(matched[0])].strip()
    if prefix.endswith(" the"): prefix=prefix[:-4].strip()
    if prefix not in ALLOWED: raise ValueError("outside supported grammar")
    blocked={cell(p) for p in payload.get("blocked",[])}
    model=Intent().fit(0)
    path=resolve(cmd,landmarks,cell(payload["start"]),size,blocked,model)
    return {"path":path,"steps":len(path)-1}

def respond(raw):
    ident=None
    try:
        if len(raw)>250000: raise ValueError("request too large")
        request=json.loads(raw);ident=request["id"]
        if not isinstance(ident,str) or not 1<=len(ident)<=128: raise ValueError("invalid request id")
        return json.dumps({"id":ident,"ok":True,"result":evaluate(request["payload"])},allow_nan=False)
    except (ValueError,TypeError,KeyError,IndexError,OverflowError,AttributeError) as exc:
        return json.dumps({"id":ident,"ok":False,"error":str(exc)[:200]})
def main():
    import rclpy
    from std_msgs.msg import String
    rclpy.init()
    node=rclpy.create_node("neural_navigator_research_adapter")
    pub=node.create_publisher(String,"/neural_navigator/result",10)
    def callback(msg):
        out=String();out.data=respond(msg.data);pub.publish(out)
    sub=node.create_subscription(String,"/neural_navigator/request",callback,10)
    try: rclpy.spin(node)
    except KeyboardInterrupt: pass
    finally:
        node.destroy_node()
        if rclpy.ok():rclpy.shutdown()
if __name__=="__main__":main()
