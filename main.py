import tkinter as tk
from threading import Thread
from UI.GUI import MainUI
from file_handller.file_handller import FileHandler, Ploter

FL = FileHandler()
ui = MainUI()

FL.on_status = ui.set_status


def main():
    global FL, ui

    

    def get_music_path(*args):
        paths = ui.get_paths()
        try:
            FL.musics_path = paths["music"]
        except Exception as e:
            ui.set_status(str(e))

    def get_media_path(*args):
        paths = ui.get_paths()
        try:
            FL.media_path = paths["media"]
        except Exception as e:
            ui.set_status(str(e))

    def get_output_path(*args):
        paths = ui.get_paths()
        try:
            FL.output_path = paths["output"]
        except Exception as e:
            ui.set_status(str(e))

    # Tkinter TRACE
    ui.music_path_var = tk.StringVar()
    ui.music_path.config(textvariable=ui.music_path_var)
    ui.music_path_var.trace_add("write", get_music_path)

    ui.media_path_var = tk.StringVar()
    ui.media_path.config(textvariable=ui.media_path_var)
    ui.media_path_var.trace_add("write", get_media_path)

    ui.output_path_var = tk.StringVar()
    ui.output_path.config(textvariable=ui.output_path_var)
    ui.output_path_var.trace_add("write", get_output_path)

  
    @ui.on_copy
    def copy_action():
        ui.set_status('Loading . . .')
        ui.show_progress()
        ui.update_progress(0, "starting")

        plotter = Ploter(FL)
        fig = plotter.circle_plot()
        if fig:
            ui.update_plot(fig)

        ui.set_status("copying")

        def do_copy():
            try:
                total, errors = FL.copy_to(
                    move_instead=False,
                    progress_callback=lambda p, t: ui.update_progress(p, t)
                )
                ui.set_status(f"{total} : Files have been copied , {errors}  : Error")
            except Exception as e:
                ui.set_status(str(e))
            finally:
                ui.update_progress(100, 'Finish')
                ui.root.after(3000, ui.hide_progress)

        Thread(target=do_copy, daemon=True).start()

    
    @ui.on_cut
    def cut_action():
        ui.set_status('Loading . . .')
        ui.show_progress()
        ui.update_progress(0, 'starting')

        plotter = Ploter(FL)
        fig = plotter.circle_plot()
        if fig:
            ui.update_plot(fig)

        ui.set_status("loading . . .")

        def do_cut():
            try:
                total, errors = FL.copy_to(
                    move_instead=True,
                    progress_callback=lambda p, t: ui.update_progress(p, t)
                )
                ui.set_status(f"{total} : Files have been copied , {errors}  : Error")
            except Exception as e:
                ui.set_status(str(e))
            finally:
                ui.update_progress(100, "finish")
                ui.root.after(3000, ui.hide_progress)

        Thread(target=do_cut, daemon=True).start()


   
    def on_closing():
        ui.root.quit()      
        ui.root.destroy()   

    ui.root.protocol("WM_DELETE_WINDOW", on_closing)
   


    ui.run()


if __name__ == "__main__":
    main()