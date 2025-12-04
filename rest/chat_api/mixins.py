from django.http import HttpResponse
class HttpResponseMixin(object):
    def render_to_http_renponse(self,json_data):
        # 1000 lines 
        return HttpResponse(json_data,content_type ='application/json') 
    



#.......Serialize Mixin..................

from django.core.serializers import serialize
import json


class SerializeMixin(object):
    def serialize(self,qs):
        json_data = serialize('json',qs)

        pdict = json.loads(json_data)                      # remove the   model and id in the output.........
        final_list = []
        for i in pdict:
            emp_data = i['fields']
            final_list.append(emp_data)
        json_data = json.dumps(final_list)
        return json_data

