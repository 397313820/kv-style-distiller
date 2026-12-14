"""Create a portable KV decision board. Usage: python board.py project.json board.html"""
import argparse
import json
import math
from pathlib import Path
import re

def require(condition, message):
    if not condition:
        raise ValueError(message)

def check(data):
    for key in ('title','concept','brief','why','style','avoid'):
        require(isinstance(data[key],str) and data[key].strip(),key+' 不能为空')
    require(re.fullmatch(r'[1-9][0-9]*:[1-9][0-9]*',data['ratio']), '比例应为宽:高')
    require(isinstance(data['keywords'],list) and all(isinstance(x,str) for x in data['keywords']), '关键词应为文字数组')
    sets=[]
    for group, fields in [('motifs',['name','idea','accent']),('words',['main','sub']),('frames',['name','idea']),('palettes',['name','idea'])]:
        ids=set()
        for item in data[group]:
            code=item['id']
            require(re.fullmatch('[A-Za-z0-9_-]+',code) and code not in ids, '编号无效或重复 '+code)
            ids.add(code)
            require(all(isinstance(item[f],str) for f in fields),code+' 的内容须为文本')
            path=item.get('shape','') if group=='motifs' else item.get('line','') if group=='frames' else ''
            require(re.fullmatch(r'[0-9., +\-MmLlHhVvCcSsQqTtAaZzEe]*',path), code+' 请仅使用 SVG 路径数据')
            if group=='frames':
                for rect in ('hero','type'):
                    x,y,w,h=item[rect]
                    require(0<=x<x+w<=100 and 0<=y<y+h<=100,code+' '+rect+' 范围越界')
            if group=='palettes':
                colors=item['colors']
                require(len(colors)==5,code+' 需要五个颜色')
                for name,value,pct,role in colors:
                    require(re.fullmatch('#[0-9a-fA-F]{6}',value) and 0<pct<=100 and name and role,code+' 色值、占比或用途不正确')
                require(math.isclose(sum(c[2] for c in colors),100,abs_tol=0.001),code+' 面积占比合计应为 100%')
        sets.append(ids)
    a,b,w,f,p=data['pick']
    require(a!=b and (not b or b in sets[0]) and all(k in s for k,s in zip([a,w,f,p],sets)), '检查推荐编号及主辅母题')

def render(data):
    check(data)
    template=(Path(__file__).resolve().parents[1]/'assets'/'board.html').read_text(encoding='utf-8-sig')
    payload=json.dumps(data,ensure_ascii=False,allow_nan=False).replace('<',r'\u003c')
    return template.replace('@@PROJECT@@',payload)

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source',type=Path)
    cli.add_argument('target',type=Path)
    args=cli.parse_args()
    try:
        require(args.target.suffix.lower()=='.html' and args.source.resolve()!=args.target.resolve(),'输出须为单独的 HTML 文件')
        html=render(json.loads(args.source.read_text(encoding='utf-8-sig')))
        args.target.write_text(html,encoding='utf-8')
        print(args.target)
    except (ValueError,KeyError,TypeError,OSError) as exc:
        cli.error(str(exc))

if __name__=='__main__':
    main()
