from nicegui import ui
import os

# 1. Database Setup
if not os.path.exists('subscribers.csv'):
    with open('subscribers.csv', 'w') as f:
        f.write('Email\n')

# 2. Global Cart Tracker
cart_count = 0
cart_badge = None

def add_to_cart():
    global cart_count, cart_badge
    cart_count += 1
    if cart_badge:
        cart_badge.text = str(cart_count)
    ui.notify('Item added to your cart! 🍵', position='top', type='positive')

# 3. Setup Styles
def setup_head():
    ui.add_head_html('''
        <script src="https://cdn.tailwindcss.com"></script>
        <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=Inter:wght@300;400;600&display=swap" rel="stylesheet">
        <style>
            body { font-family: 'Inter', sans-serif; margin: 0; background-color: #fdfbf7; }
            .font-serif { font-family: 'Playfair Display', serif; }
            .hero-bg {
                background-image: linear-gradient(to right, rgba(235, 230, 220, 0.95) 20%, rgba(235, 230, 220, 0.3)), 
                                  url('https://images.unsplash.com/photo-1576092768241-dec231879fc3?ixlib=rb-4.0.3&auto=format&fit=crop&w=2000&q=80');
                background-size: cover;
                background-position: center;
            }
        </style>
    ''')

# 4. Navigation Bar
def nav_bar():
    global cart_badge
    with ui.dialog() as subscribe_dialog, ui.card().classes('p-8 items-center bg-white/95 backdrop-blur-md'):
        ui.label('Join the Lonikush Waitlist').classes('font-serif text-3xl text-gray-800 mb-2')
        ui.label('Get early access to our signature menu.').classes('text-sm text-gray-600 mb-6 text-center')
        email_input = ui.input('Your Email Address').classes('w-full mb-6')
        def handle_submit():
            if email_input.value:
                with open('subscribers.csv', 'a') as f:
                    f.write(email_input.value + '\n')
                ui.notify('Success! 🎉', type='positive')
                email_input.value = ''
                subscribe_dialog.close()
        ui.button('SUBSCRIBE NOW', on_click=handle_submit).classes('bg-[#527960] text-white px-6 py-3 w-full rounded-none font-bold')

    with ui.row().classes('w-full justify-between items-center px-6 md:px-12 py-6 bg-white/40 backdrop-blur-md absolute top-0 z-50 shadow-sm'):
        with ui.row().classes('items-center gap-2 cursor-pointer').on('click', lambda: ui.navigate.to('/')):
            ui.label('L').classes('w-8 h-8 bg-yellow-400 rounded-full flex items-center justify-center text-white font-bold')
            ui.label('Lonikush').classes('text-xl font-serif tracking-wide')
        with ui.row().classes('flex items-center gap-4'):
            ui.button('SUBSCRIBE', on_click=subscribe_dialog.open).classes('bg-transparent border border-[#527960] text-[#527960] px-4 py-2 rounded-none font-semibold')
            ui.button('SHOP', on_click=lambda: ui.navigate.to('/collection')).classes('bg-[#527960] text-white px-4 py-2 rounded-none font-semibold')
            with ui.row().classes('relative'):
                ui.label('🛍️').classes('text-2xl')
                cart_badge = ui.label(str(cart_count)).classes('absolute -top-2 -right-2 bg-[#c2714f] text-white text-[10px] font-bold w-5 h-5 flex items-center justify-center rounded-full')

@ui.page('/')
def home_page():
    setup_head()
    with ui.element('div').classes('hero-bg min-h-screen w-full flex flex-col relative'):
        nav_bar()
        with ui.row().classes('w-full flex-grow px-6 md:px-12 items-center grid grid-cols-1 md:grid-cols-2 gap-12 pt-32'):
            with ui.column().classes('max-w-xl'):
                ui.label('ETHICALLY SOURCED').classes('text-[#527960] text-sm tracking-widest font-semibold')
                ui.label('Where Every Sip Tells a Story').classes('font-serif text-5xl md:text-7xl leading-tight text-[#2d3748]')
                ui.button('EXPLORE COLLECTION', on_click=lambda: ui.navigate.to('/collection')).classes('bg-[#527960] text-white px-8 py-4 rounded-none mt-8 font-semibold')
            with ui.column().classes('items-end w-full hidden md:flex'):
                with ui.column().classes('bg-white/60 backdrop-blur-md p-8 border border-white/40 shadow-xl max-w-sm'):
                    ui.label("TODAY'S PICK").classes('text-[#527960] text-xs font-semibold mb-2')
                    ui.label('Golden Darjeeling').classes('font-serif text-2xl text-gray-800')
                    ui.button('ADD TO CART', on_click=add_to_cart).classes('bg-[#c2714f] text-white px-6 py-2 rounded-none mt-4 font-semibold')

@ui.page('/collection')
def collection_page():
    setup_head()
    nav_bar()
    with ui.column().classes('w-full px-6 md:px-12 pt-32 pb-12 items-center'):
        ui.label('Our Signature Menu').classes('font-serif text-4xl md:text-5xl text-[#2d3748] mb-12')
        with ui.row().classes('grid grid-cols-1 md:grid-cols-3 gap-8 w-full max-w-6xl'):
            # Product 1
            with ui.column().classes('bg-white shadow-md border overflow-hidden w-full'):
                ui.image('https://images.unsplash.com/photo-1588195538326-c5b1e9f80a1b?auto=format&fit=crop&w=800&q=80').classes('w-full h-56 object-cover')
                with ui.column().classes('p-8 items-center text-center w-full'):
                    ui.label('Medovik Honey Cake').classes('font-serif text-2xl text-gray-800 mb-2')
                    ui.button('ADD - $8.00', on_click=add_to_cart).classes('bg-[#c2714f] text-white px-6 py-3 w-full rounded-none font-bold')
            # Product 2
            with ui.column().classes('bg-white shadow-md border overflow-hidden w-full'):
                ui.image('https://images.unsplash.com/photo-1578985545062-69928b1d9587?auto=format&fit=crop&w=800&q=80').classes('w-full h-56 object-cover')
                with ui.column().classes('p-8 items-center text-center w-full'):
                    ui.label('Kyiv Cake').classes('font-serif text-2xl text-gray-800 mb-2')
                    ui.button('ADD - $9.50', on_click=add_to_cart).classes('bg-[#c2714f] text-white px-6 py-3 w-full rounded-none font-bold')
            # Product 3
            with ui.column().classes('bg-white shadow-md border overflow-hidden w-full'):
                ui.image('https://images.unsplash.com/photo-1597481499750-3e6b22637e12?auto=format&fit=crop&w=800&q=80').classes('w-full h-56 object-cover')
                with ui.column().classes('p-8 items-center text-center w-full'):
                    ui.label('Carpathian Berry Tea').classes('font-serif text-2xl text-gray-800 mb-2')
                    ui.button('ADD - $12.00', on_click=add_to_cart).classes('bg-[#c2714f] text-white px-6 py-3 w-full rounded-none font-bold')

# 5. Start the server (Cloud-Ready)
port = int(os.environ.get('PORT', 8088))
ui.run(host='0.0.0.0', port=port, reload=False)
