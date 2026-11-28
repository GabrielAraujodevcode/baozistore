"""Gera o rascunho do relatório Baozi Store sem dependências externas."""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "docs" / "relatorio-trabalho.pdf"
W, H = 595, 842
pages = []

def esc(s):
    return s.encode("cp1252", "replace").decode("latin1").replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")

class Page:
    def __init__(self): self.ops=[]
    def text(self,x,y,s,size=11,color=(.10,.16,.25),bold=False):
        r,g,b=color; font="F2" if bold else "F1"
        self.ops.append(f"{r:.3f} {g:.3f} {b:.3f} rg BT /{font} {size} Tf 1 0 0 1 {x:.1f} {y:.1f} Tm ({esc(s)}) Tj ET")
    def line(self,x1,y1,x2,y2,color=(.65,.72,.81),width=1):
        r,g,b=color; self.ops.append(f"{r:.3f} {g:.3f} {b:.3f} RG {width} w {x1} {y1} m {x2} {y2} l S")
    def rect(self,x,y,w,h,fill=None,stroke=(.65,.72,.81),dash=False):
        if fill:
            r,g,b=fill; self.ops.append(f"{r:.3f} {g:.3f} {b:.3f} rg {x} {y} {w} {h} re f")
        r,g,b=stroke; self.ops.append(f"{r:.3f} {g:.3f} {b:.3f} RG 1 w {'[4 3] 0 d' if dash else '[] 0 d'} {x} {y} {w} {h} re S [] 0 d")
    def ellipse(self,cx,cy,rx,ry,fill=(.92,.96,1),stroke=(.14,.39,.80)):
        k=.55228475; self.ops.append(f"{fill[0]} {fill[1]} {fill[2]} rg {stroke[0]} {stroke[1]} {stroke[2]} RG 1.4 w {cx-rx} {cy} m {cx-rx} {cy+k*ry} {cx-k*rx} {cy+ry} {cx} {cy+ry} c {cx+k*rx} {cy+ry} {cx+rx} {cy+k*ry} {cx+rx} {cy} c {cx+rx} {cy-k*ry} {cx+k*rx} {cy-ry} {cx} {cy-ry} c {cx-k*rx} {cy-ry} {cx-rx} {cy-k*ry} {cx-rx} {cy} c B")
    def wrap(self,x,y,s,width=480,size=11,leading=16,bold=False,color=(.10,.16,.25)):
        words=s.split(); line=""
        for word in words:
            test=(line+" "+word).strip()
            if len(test)*size*.48>width and line:
                self.text(x,y,line,size,color,bold); y-=leading; line=word
            else: line=test
        if line:self.text(x,y,line,size,color,bold); y-=leading
        return y
    def heading(self,y,s):
        self.text(50,y,s,17,(.09,.23,.41),True); self.line(50,y-10,545,y-10,(.78,.85,.93),2); return y-34
    def box(self,x,y,w,h,title,detail):
        self.rect(x,y,w,h,(.98,.99,1),(.62,.68,.75),True); self.text(x+10,y+h-19,title,10,(.20,.27,.37),True)
        self.wrap(x+10,y+h-37,detail,w-20,9,13,color=(.42,.47,.54))

def new_page():
    p=Page(); pages.append(p); return p

# Capa
p=new_page()
p.rect(0,0,W,H,(.97,.985,1),(1,1,1))
p.text(90,640,"TRABALHO DE DESENVOLVIMENTO WEB",13,(.18,.38,.62),True)
p.text(90,607,"BACK-END · 2026",13,(.18,.38,.62),True)
p.text(90,530,"Baozi Store",34,(.08,.22,.40),True)
p.text(90,494,"API REST para clientes, produtos e pedidos",16,(.29,.36,.45))
p.line(90,465,505,465,(.25,.48,.73),2)
p.text(90,395,"Aluno: Gabriel Henrique",13,bold=True)
p.text(90,369,"RU: 5171475",13)
p.text(90,343,"Java 17 · Spring Boot · Spring Data JPA · H2",11,(.29,.36,.45))
p.text(90,85,"Rascunho do relatório — evidências e repositório pendentes",9,(.65,.29,.10))

# Caso e diagrama
p=new_page(); y=p.heading(790,"1. Descrição do estudo de caso")
y=p.wrap(50,y,"A Baozi Store é uma pequena loja que vende pãozinho chinês por unidade. Para organizar as vendas, foi desenvolvido um sistema simples para controlar clientes, produtos e pedidos.")
y=p.wrap(50,y-5,"O cliente Gabriel Henrique RU 5171475 foi cadastrado no sistema. A loja vende o produto Pãozinho chinês por R$ 8,50 a unidade. Em um determinado momento, esse cliente realizou um pedido de 2 unidades. O sistema registra o cliente, o produto comprado e a quantidade solicitada.")
y=p.heading(y-10,"2. Diagrama de caso de uso")
p.text(50,y,"Ator principal: Usuário da API. Casos de uso: CRUD de Cliente, Produto e Pedido.",10)
bx,by=205,90; p.rect(bx,by,350,420,(1,1,1),(.30,.38,.48))
p.text(bx+90,by+397,"Baozi Store API REST",12,(.09,.23,.41),True)
# Ator e associações com os 12 casos de uso.
p.ellipse(95,365,10,10,(1,1,1),(.1,.15,.22)); p.line(95,355,95,320,(.1,.15,.22),2); p.line(78,342,112,342,(.1,.15,.22),2); p.line(95,320,80,297,(.1,.15,.22),2); p.line(95,320,110,297,(.1,.15,.22),2)
p.text(52,278,"Usuário",10,bold=True); p.text(52,265,"da API",10,bold=True)
centers=[245,380,515]; rows_y=[by+340,by+260,by+180,by+100]
entity_cases=[["Criar cliente","Listar clientes","Consultar cliente ID","Excluir cliente"], ["Criar produto","Listar produtos","Consultar produto ID","Excluir produto"], ["Criar pedido","Listar pedidos","Consultar pedido ID","Excluir pedido"]]
for col,cx in enumerate(centers):
    for row,cy in enumerate(rows_y):
        label=entity_cases[col][row]
        p.line(107,342,cx-63,cy,(.68,.73,.80),.65)
        p.ellipse(cx,cy,61,18)
        p.text(cx-len(label)*1.85,cy-3,label,7.5)

# Especificação e endpoints
p=new_page(); y=p.heading(790,"3. Especificação da API")
y=p.wrap(50,y,"API JSON, banco relacional H2 e arquitetura MVC do Spring: modelos, repositórios Spring Data JPA e controladores REST.")
y=p.text(50,y-8,"Entidades",12,(.09,.23,.41),True) or y-20
rows=[("Cliente","id (Long), nome (String), clienteDesde (LocalDate)"),("Produto","id (Long), nome (String), preco (BigDecimal), estoque (Boolean)"),("Pedido","id (Long), clienteId (Long), produtoId (Long), quantidade (Integer)")]
for name,fields in rows:
    p.rect(50,y-27,495,28,(.95,.97,.99),(.78,.82,.87)); p.text(58,y-17,name,9,bold=True); p.text(150,y-17,fields,8.5); y-=31
y-=16; p.text(50,y,"Endpoints implementados",12,(.09,.23,.41),True); y-=24
endpoints=[("POST","/api/clientes","Criar cliente"),("GET","/api/clientes","Listar clientes"),("GET","/api/clientes/{id}","Consultar cliente"),("DELETE","/api/clientes/{id}","Excluir cliente"),("POST","/api/produtos","Criar produto"),("GET","/api/produtos","Listar produtos"),("GET","/api/produtos/{id}","Consultar produto"),("DELETE","/api/produtos/{id}","Excluir produto"),("POST","/api/pedidos","Criar pedido"),("GET","/api/pedidos","Listar pedidos"),("GET","/api/pedidos/{id}","Consultar pedido"),("DELETE","/api/pedidos/{id}","Excluir pedido")]
for i,(method,path,desc) in enumerate(endpoints):
    if i%2==0:p.rect(50,y-12,495,22,(.97,.98,.99),(.97,.98,.99))
    p.text(56,y-5,method,8.5,(.1,.3,.55),True); p.text(105,y-5,path,8.5); p.text(360,y-5,desc,8.5); y-=22

# JSON examples
p=new_page(); y=p.heading(790,"4. Exemplos de requisições")
for title,body in [("POST /api/clientes",'{\n  "nome": "Gabriel Henrique RU 5171475",\n  "clienteDesde": "2026-11-28"\n}'),("POST /api/produtos",'{\n  "nome": "Pãozinho chinês",\n  "preco": 8.50,\n  "estoque": true\n}'),("POST /api/pedidos",'{\n  "clienteId": 1,\n  "produtoId": 1,\n  "quantidade": 2\n}')]:
    p.text(50,y,title,12,(.09,.23,.41),True); y-=18; p.rect(50,y-79,495,76,(.95,.97,.99),(.82,.86,.90));
    for j,line in enumerate(body.splitlines()): p.text(64,y-22-j*15,line,9,(.15,.20,.28))
    y-=104
p.rect(50,92,495,90,(.91,.96,.99),(.74,.82,.90)); p.wrap(62,160,"Cadastros bem-sucedidos retornam HTTP 201; consultas retornam 200; exclusões bem-sucedidas retornam 204.",470,10,15)

# Evidências
p=new_page(); y=p.heading(790,"5. Evidências dos testes no Postman")
y=p.wrap(50,y,"As capturas devem mostrar a chamada, o status HTTP e o JSON de resposta. O cadastro do cliente Gabriel Henrique RU 5171475 retornou 201 Created e recebeu ID 1.")
p.rect(50,y-68,495,55,(1,.97,.93),(.94,.55,.22),True); p.wrap(60,y-30,"PENDENTE: inserir a captura real do POST de cliente enviada pelo aluno.",470,10,14,color=(.55,.25,.08))
y-=88
for title,detail in [("POST do produto e POST do pedido","Incluir evidências das duas criações e os dados do estudo de caso."),("GET geral","Incluir listagens de clientes, produtos e pedidos."),("GET por ID","Incluir consultas individuais das três entidades."),("DELETE","Incluir exclusões das três entidades depois de capturar os demais testes.")]:
    p.box(50,y-75,495,62,title,detail); y-=78
p.text(50,78,"A coleção de requisições está em baozi-store-postman.collection.json.",9,(.35,.40,.48))

# Repositório e encerramento
p=new_page(); y=p.heading(790,"6. Repositório do projeto")
y=p.wrap(50,y,"O projeto foi implementado em Java com Spring Boot, Spring Data JPA e H2. O código-fonte está organizado nos pacotes model, repository, controller e dto.")
p.rect(50,y-85,495,64,(1,.97,.93),(.94,.55,.22),True); p.wrap(60,y-45,"PENDENTE: criar/publicar o repositório e inserir aqui o link do GitHub ou similar.",470,10,14,color=(.55,.25,.08))
p.text(50,570,"Checklist para finalizar",14,(.09,.23,.41),True)
todo=["Inserir todas as capturas exigidas pelo enunciado.","Conferir se os prints exibem nome/RU, produto, preço e quantidade.","Publicar o projeto e inserir o link do repositório.","Atualizar o PDF com as evidências e revisar antes da entrega."]
for i,s in enumerate(todo): p.text(65,535-i*27,"□  "+s,11)
p.text(50,90,"Baozi Store API · Desenvolvimento Web Back-End · 2026",9,(.40,.46,.53))

def pdf_bytes(pages):
    objects=[]
    def add(obj): objects.append(obj); return len(objects)
    catalog_id=add(b""); pages_id=add(b""); font1=add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"); font2=add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")
    page_ids=[]
    for page in pages:
        content="\n".join(page.ops).encode("latin1")
        stream_id=add(b"<< /Length "+str(len(content)).encode()+b" >>\nstream\n"+content+b"\nendstream")
        page_id=add(b""); page_ids.append(page_id)
        objects[page_id-1]=f"<< /Type /Page /Parent {pages_id} 0 R /MediaBox [0 0 {W} {H}] /Resources << /Font << /F1 {font1} 0 R /F2 {font2} 0 R >> >> /Contents {stream_id} 0 R >>".encode()
    objects[pages_id-1]=("<< /Type /Pages /Kids ["+" ".join(f"{i} 0 R" for i in page_ids)+f"] /Count {len(page_ids)} >>").encode()
    objects[catalog_id-1]=f"<< /Type /Catalog /Pages {pages_id} 0 R >>".encode()
    out=bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"); offsets=[0]
    for i,obj in enumerate(objects,1):
        offsets.append(len(out)); out.extend(f"{i} 0 obj\n".encode()+obj+b"\nendobj\n")
    xref=len(out); out.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode())
    for offset in offsets[1:]: out.extend(f"{offset:010d} 00000 n \n".encode())
    out.extend(f"trailer\n<< /Size {len(offsets)} /Root {catalog_id} 0 R >>\nstartxref\n{xref}\n%%EOF".encode())
    return bytes(out)

OUT.parent.mkdir(parents=True,exist_ok=True)
OUT.write_bytes(pdf_bytes(pages))
print(f"Gerado: {OUT} ({len(pages)} páginas; rascunho com evidências pendentes)")
