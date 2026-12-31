"""Downloads the real-world scans (surfaces, plants, rocks, sky) that the 3D scenes use. All are CC0 from Poly Haven.   python fetch.py"""
import json,os,sys,urllib.request,concurrent.futures as cf
R=os.environ.get('SCANS',os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets'))
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'asset-fetch/1.0'}),timeout=60).read()
def dl(u,p):
    if os.path.exists(p): return
    os.makedirs(os.path.dirname(p),exist_ok=True); d=get(u); open(p,'wb').write(d)
def files(n):
    p=f'{R}/api/{n}.json'
    if not os.path.exists(p): os.makedirs(R+'/api',exist_ok=True); open(p,'wb').write(get('https://api.polyhaven.com/files/'+n))
    return json.load(open(p))
def tex(n,res='1k'):
    f=files(n); o=[]
    for k,out in (('Diffuse','diff'),('Rough','rough'),('Displacement','disp')):
        k=k if k in f else {'Diffuse':'diff','Rough':'rough','Displacement':'disp'}[k]
        if k not in f: print('no',k,n,list(f)[:12]); continue
        e=f[k][res]; e=e.get('jpg') or e.get('png'); o.append((e['url'],f'{R}/tex/{n}_{out}.jpg'))
    return o
def hdri(n,res='4k'): return [(files(n)['hdri'][res]['hdr']['url'],f'{R}/hdri/{n}.hdr')]
def model(n,res='1k'):
    g=files(n)['gltf'][res]['gltf']; o=[(g['url'],f'{R}/model/{n}/{n}.gltf')]
    return o+[(v['url'],f'{R}/model/{n}/{k}') for k,v in g['include'].items()]
def run(jobs):
    with cf.ThreadPoolExecutor(8) as ex:
        for f in [ex.submit(dl,*j) for j in jobs]:
            try: f.result()
            except Exception as e: print('ERR',e)
TEX='''aerial_grass_rock aerial_rocks_02 blue_painted_planks brown_leather brown_mud_rocks_01 castle_brick_01 clay_roof_tiles_02 coast_sand_01
concrete_wall_007 corrugated_iron cotton_jersey dark_rock dark_wooden_planks denim_fabric gravelly_sand green_metal_rust jersey_melange leafy_grass
marble_cliff_01 medieval_blocks_02 metal_plate oak_wood_planks palm_tree_bark pine_bark raw_plank_wall red_brick_03 rock_face roof_slates_02
rough_linen rusty_metal_02 sandstone_blocks_05 snow_02 thatch_roof_angled weathered_planks white_plaster_02 wood_table_001
brown_planks_05 clay_plaster marble_mosaic_tiles quatrefoil_jacquard_fabric red_sand sandstone_blocks_08 sandstone_cracks terracotta_floor_tiles'''.split()
MODEL='''Lantern_01 boulder_01 celandine_01 dutch_ship_medium fern_02 fir_sapling_medium flower_empodium flower_gazania grass_medium_01 grass_medium_02
lambis_shell namaqualand_boulder_02 namaqualand_boulder_04 periwinkle_plant rock_07 shrub_02 treasure_chest wine_barrel_01 wooden_crate_01
wooden_crate_02 Ukulele_01 brass_pot_01 brass_vase_01 brass_vase_03 ceramic_vase_02 cheiridopsis_succulent namaqualand_boulder_05 namaqualand_boulder_06 planter_pot_clay potted_plant_04 quiver_tree_02 wild_rooibos_bush'''.split()
HDRI='''kloofendal_43d_clear_puresky:4k kloofendal_48d_partly_cloudy_puresky:8k'''.split()
if __name__=='__main__':
    J=[]
    for kind,names in((tex,TEX),(model,MODEL),(hdri,HDRI)):
        for n in names: J+=kind(*n.split(':'))
    run(J); print(len(J),'files')
