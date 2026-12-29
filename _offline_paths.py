"""Path checks for explicitly selected ComfyUI media, outputs and per-pack files."""
from pathlib import Path
from shutil import which
import os
import folder_paths

MEDIA = {'.mp4','.mov','.webm','.mkv','.avi','.wav','.mp3','.flac','.aac','.m4a','.ogg','.opus','.webp','.gif','.png','.jpg','.jpeg','.bmp','.tif','.tiff','.avif','.m4v','.flv','.mpeg','.mpg','.mka','.wma','.exr','.heic','.opus'}
def _path(value):
    raw = os.fspath(value)
    if not raw.strip() or any(ord(c)<32 for c in raw) or '\\' in raw or ':' in raw or '..' in Path(raw).parts:
        raise ValueError('请使用 ComfyUI 媒体目录内的路径，不支持网址、上级目录或控制字符。')
    return Path(raw)

def checked(value, roots, suffixes=None, *, file=False, directory=False):
    path = _path(value)
    for item in roots:
        base = Path(item).absolute()
        target = path if path.is_absolute() else base / path
        if not target.is_relative_to(base):
            continue
        if not target.resolve().is_relative_to(base.resolve()):
            continue
        # No link components or hardlinked destination files in user-controlled paths.
        if any(q.is_symlink() for q in (target, *target.parents) if q.is_relative_to(base)):
            raise ValueError('不支持软链接文件或目录，请在指定的 ComfyUI 目录内使用普通文件。')
        if target.exists() and not target.is_dir() and (not target.is_file() or target.stat().st_nlink != 1):
            raise ValueError('仅支持独立的普通文件。')
        if suffixes and target.suffix.lower() not in suffixes:
            raise ValueError('文件类型不支持，请使用以下扩展名 ' + ', '.join(sorted(suffixes)))
        if file and not target.is_file(): continue
        if directory and not target.is_dir(): continue
        return str(target)
    raise ValueError('文件不存在或路径不在允许的 ComfyUI 目录内，请检查输入媒体与指定目录。')

def leaf(value):
    p=_path(value)
    if p.name!=str(value) or p.name in ('','.','..') or p.name.startswith('-'):
        raise ValueError('请填写单个文件或目录名，不允许嵌套路径。')
    return p.name

def media(value, suffixes=MEDIA):
    if value is None or value=='':return value
    roots=[folder_paths.get_input_directory(),folder_paths.get_output_directory(),folder_paths.get_temp_directory()]
    p=_path(value)
    if "'" in str(p):
        raise ValueError('媒体文件路径不能包含单引号。')
    if not p.is_absolute() and len(p.parts)>1 and p.parts[0] in ('input','output','temp'):
        p=Path(roots[('input','output','temp').index(p.parts[0])]).joinpath(*p.parts[1:])
    return checked(p,roots,suffixes,file=True)

def output(value,suffixes=MEDIA):
    p=_path(value)
    if not p.is_absolute() and len(p.parts)>1 and p.parts[0]=='output':p=Path(*p.parts[1:])
    return checked(p,[folder_paths.get_output_directory()],suffixes)

def tool(value, name):
    allowed=which(name)
    if not allowed:raise ValueError(f'系统 PATH 缺少 {name}，请由管理员在镜像中离线准备。')
    if value not in (name,allowed,'',None):
        raise ValueError(f'仅允许管理员 PATH 中的 {name}。请将工具路径设置为 {name}。')
    return allowed
