"""Optional adapters for the local dashboard. Default mode only prints simulated events."""
import argparse, os, smtplib, ssl, json, time
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, build_opener, ProxyHandler, HTTPRedirectHandler
from email.message import EmailMessage

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args):
        return None

def point(r):
    return ('vehicle,source=simulation lat=%f,lon=%f,speed=%f,distance=%f,locked=%s %d' %
            (r['lat'],r['lon'],r['speed'],r['metres'],str(bool(r['locked'])).lower(),r['at'])).encode()

def upload(r):
    url=os.environ['INFLUX_URL'].rstrip('/')
    if urlsplit(url).scheme!='https' and urlsplit(url).hostname not in ('localhost','127.0.0.1'):
        raise ValueError('Use HTTPS for remote writes.')
    params=urlencode(dict(org=os.environ['INFLUX_ORG'],bucket=os.environ['INFLUX_BUCKET'],precision='ms'))
    req=Request(url+'/api/v2/write?'+params,data=point(r),headers={'Content-Type':'text/plain','Authorization':'Token '+os.environ['INFLUX_TOKEN']})
    with build_opener(NoRedirect()).open(req,timeout=8) as res:
        if res.status!=204: raise ValueError('Check write response')

def message(r,event,sender,to):
    m=EmailMessage()
    m['From']=sender
    m['To']=to
    m['Subject']='Vehicle lab simulation | '+event
    m.set_content('Simulated event only. '+event+'\nPosition %.6f, %.6f\nSpeed %g km/h\nDistance from base %.1f m' %
                  (r['lat'],r['lon'],r['speed'],r['radius']))
    return m

def email(r,event):
    sender=os.environ['SMTP_USER']
    m=message(r,event,sender,os.environ['ALERT_TO'])
    with smtplib.SMTP_SSL(os.environ['SMTP_HOST'],465,context=ssl.create_default_context(),timeout=10) as server:
        server.login(sender,os.environ['SMTP_PASSWORD'])
        server.send_message(m)

def flags(r):
    a=[]
    if r['locked'] and r['speed']>5:a.append('Movement while locked')
    if r['radius']>200:a.append('Outside 200 m')
    return a

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--email',action='store_true')
    ap.add_argument('--influx',action='store_true')
    args=ap.parse_args()
    needed=(['SMTP_USER','ALERT_TO','SMTP_HOST','SMTP_PASSWORD'] if args.email else [])+(['INFLUX_BUCKET','INFLUX_TOKEN','INFLUX_ORG','INFLUX_URL'] if args.influx else [])
    for name in needed:
        if not os.environ.get(name):ap.error('Missing '+name)
    if needed and input('Enable selected external delivery of simulated data? Type SEND to confirm: ')!='SEND':return
    http=build_opener(ProxyHandler({}),NoRedirect())
    last=None
    active=[]
    print('Waiting for new simulated telemetry. Ctrl+C stops.')
    while True:
        with http.open('http://127.0.0.1:1882/position',timeout=6) as res:
            rows=json.load(res).get('trail',[])
        for r in (rows if last is not None else rows[-1:]):
            if last is not None and r['at']<=last:continue
            last=r['at']
            if args.influx:upload(r)
            current=flags(r)
            for event in current:
                if event not in active:
                    print(event,last,flush=True)
                    if args.email:email(r,event)
            active=current
        time.sleep(1)

if __name__=='__main__':
    try:main()
    except KeyboardInterrupt:pass
