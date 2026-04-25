"""Fontu reģistrācija - latviešu burtu atbalsts.

Izmanto Matplotlib iekļauto DejaVuSans.ttf fontu.
Pārreģistrē Roboto fontu UN piespiež KivyMD theme_cls izmantot to
visos font_styles, lai latviešu burti rādītos pareizi.
"""
import os
import sys


def _get_dejavu_font_paths():
    """Atgriež (regular, bold) DejaVu Sans ceļus no Matplotlib paketes."""
    try:
        import matplotlib
        mpl_dir = os.path.dirname(matplotlib.__file__)
        fonts_dir = os.path.join(mpl_dir, 'mpl-data', 'fonts', 'ttf')
        regular = os.path.join(fonts_dir, 'DejaVuSans.ttf')
        bold = os.path.join(fonts_dir, 'DejaVuSans-Bold.ttf')
        if os.path.exists(regular):
            return regular, bold if os.path.exists(bold) else regular
    except Exception:
        pass
    return None, None


def _get_system_font_paths():
    if sys.platform.startswith('win'):
        windir = os.environ.get('WINDIR', 'C:\\Windows')
        fonts_dir = os.path.join(windir, 'Fonts')
        for r, b in [('segoeui.ttf', 'segoeuib.ttf'),
                     ('arial.ttf', 'arialbd.ttf')]:
            rp = os.path.join(fonts_dir, r)
            bp = os.path.join(fonts_dir, b)
            if os.path.exists(rp):
                return rp, bp if os.path.exists(bp) else rp
    elif sys.platform == 'darwin':
        for p in ['/System/Library/Fonts/Helvetica.ttc']:
            if os.path.exists(p):
                return p, p
    else:
        for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
            if os.path.exists(p):
                bold = p.replace('Sans.ttf', 'Sans-Bold.ttf')
                return p, bold if os.path.exists(bold) else p
    return None, None


# Globāls mainīgais lai citi moduļi varētu piekļūt fonta ceļam
LATVIAN_FONT_PATH = None
LATVIAN_FONT_BOLD_PATH = None


def register_fonts():
    """Reģistrē fontu ar latviešu burtu atbalstu."""
    global LATVIAN_FONT_PATH, LATVIAN_FONT_BOLD_PATH

    print('=' * 60)
    print('[fonts] Saac fontu registreshanu...')

    # 1. mēģinājums: DejaVu Sans no Matplotlib
    regular, bold = _get_dejavu_font_paths()
    source = 'Matplotlib DejaVu Sans'

    # 2. mēģinājums: sistēmas fonts
    if not regular:
        regular, bold = _get_system_font_paths()
        source = 'sistemas fonts'

    if not regular:
        print('[fonts] BRIDINAJUMS: nevareja atrast nevienu fontu!')
        print('=' * 60)
        return False

    LATVIAN_FONT_PATH = regular
    LATVIAN_FONT_BOLD_PATH = bold

    try:
        from kivy.core.text import LabelBase

        # Pārreģistrē Roboto (KivyMD noklusējuma fonts)
        LabelBase.register(
            name='Roboto',
            fn_regular=regular,
            fn_bold=bold,
        )
        # Reģistrē arī ar nosaukumu 'LatvianFont' priekš tieša izsaukuma
        LabelBase.register(
            name='LatvianFont',
            fn_regular=regular,
            fn_bold=bold,
        )

        print(f'[fonts] Avots: {source}')
        print(f'[fonts] Regular: {regular}')
        print(f'[fonts] Bold:    {bold}')
        print('=' * 60)
        return True
    except Exception as e:
        print(f'[fonts] KLUDA: {e}')
        print('=' * 60)
        return False


def patch_kivymd_fonts():
    """Piespiež KivyMD theme_cls izmantot mūsu fontu visos font_styles.

    KivyMD pati izveido font_styles dictonary ar fontiem 'Roboto', 'RobotoLight',
    'RobotoThin' utt. Mēs reģistrējam visus šos vārdus, lai tie izmanto
    mūsu DejaVu fontu.
    """
    if not LATVIAN_FONT_PATH:
        return False

    try:
        from kivy.core.text import LabelBase

        # KivyMD izmanto šos fontu vārdus dažādiem font_style
        font_aliases = ['Roboto', 'RobotoLight', 'RobotoThin',
                       'RobotoMedium', 'RobotoBold', 'RobotoBlack',
                       'Icons']  # Icons paliek priekš ikonām

        for alias in font_aliases:
            if alias == 'Icons':
                continue  # neaiztiekam ikonu fontu!
            try:
                LabelBase.register(
                    name=alias,
                    fn_regular=LATVIAN_FONT_PATH,
                    fn_bold=LATVIAN_FONT_BOLD_PATH,
                )
            except Exception:
                pass

        print('[fonts] KivyMD font_styles parakstiti uz DejaVu Sans')
        return True
    except Exception as e:
        print(f'[fonts] KivyMD patch kluda: {e}')
        return False
