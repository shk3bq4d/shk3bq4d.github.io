import cgi
import cgitb
cgitb.enable()

form = cgi.FieldStorage()

url = None
try:
    url = form.getvalue('url')
except:
    pass
api_key = 'd2ad816edb1349d8861959fc3adf4a2b' # http://jemby.ly.lan:8096/web/index.html#!/apikeys
if url is None or len(url.strip()) == 0:
    url = 'http://jemby:8096/emby/Items/efac83dfcbad7d1d0ecb04c8ce909367/Download?api_key={}'.format(api_key)

print("Content-Type: text/html")    # HTML is following
print('')                           # blank line, end of headers
print("""<html>
<body>
    <audio autoplay="autoplay" controls="controls" height="50px" width="100px">
          <source src="{url}" type="audio/mpeg" />
              <embed height="50px" width="100px" src="{url}" />
    </audio>
    </body></html>""".format(url=url))
