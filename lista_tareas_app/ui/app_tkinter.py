import tkinter as tk
from tkinter import ttk, messagebox
from modelos.tarea import Tarea

class AppTareas(tk.Tk):
    """
    Capa UI: Interfaz gráfica de la aplicación Lista de Tareas.
    Versión Semana 16: Con atajos de teclado mejorados.
    """
    
    def __init__(self, servicio):
        super().__init__()
        self.servicio = servicio
        self._id_tarea_seleccionada = None
        self.title("Lista de Tareas - Sistema CRUD (Semana 16)")
        self.geometry("820x520")
        self.configure(bg="#f4f4f9")
        
        self._configurar_interfaz()
        self._aplicar_estilos()
        self._registrar_eventos()
        self._actualizar_tabla()
    
    # ==========================================================
    # ESTILOS
    # ==========================================================
    def _aplicar_estilos(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        
        style.configure(
            "Treeview",
            background="#ffffff",
            foreground="#333333",
            rowheight=25
        )
        style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold"),
            background="#e0e0e0"
        )
        style.map("Treeview", background=[("selected", "#4a90e2")])
        
        style.configure(
            "Agregar.TButton",
            font=("Arial", 10, "bold"),
            background="#4CAF50",
            foreground="white",
            padding=5
        )
        style.configure(
            "Completar.TButton",
            font=("Arial", 10, "bold"),
            background="#2196F3",
            foreground="white",
            padding=5
        )
        style.configure(
            "Eliminar.TButton",
            font=("Arial", 10, "bold"),
            background="#f44336",
            foreground="white",
            padding=5
        )
        style.configure(
            "Limpiar.TButton",
            font=("Arial", 10, "bold"),
            background="#9e9e9e",
            foreground="white",
            padding=5
        )
    
    # ==========================================================
    # INTERFAZ
    # ==========================================================
    def _configurar_interfaz(self):
        frame_form = tk.Frame(self, bg="#f4f4f9")
        frame_form.pack(pady=5, padx=20, fill="x")
        
        tk.Label(
            frame_form, text="Descripción:", bg="#f4f4f9", font=("Arial", 10)
        ).grid(row=0, column=0, padx=5, pady=5, sticky="w")
        
        self.ent_descripcion = ttk.Entry(frame_form, width=60)
        self.ent_descripcion.grid(row=0, column=1, padx=5, pady=5, sticky="w")
        
        # ✅ MENSAJE ACTUALIZADO con nuevos atajos de teclado
        self.lbl_estado = tk.Label(
            self,
            text="Listo. Enter: añadir | C: completar | D/Delete: eliminar | Escape: cerrar",
            bg="#f4f4f9",
            fg="#1d3b6b",
            font=("Arial", 10, "italic"),
            anchor="w"
        )
        self.lbl_estado.pack(padx=20, fill="x")
        
        frame_btns = tk.Frame(self, bg="#f4f4f9")
        frame_btns.pack(pady=5, padx=20, fill="x")
        
        self.btn_agregar = ttk.Button(
            frame_btns, text="Añadir Tarea", style="Agregar.TButton", command=self._agregar_tarea
        )
        self.btn_agregar.pack(side=tk.LEFT, padx=5)
        
        self.btn_completar = ttk.Button(
            frame_btns, text="Marcar Completada", style="Completar.TButton", command=self._marcar_completada
        )
        self.btn_completar.pack(side=tk.LEFT, padx=5)
        
        self.btn_eliminar = ttk.Button(
            frame_btns, text="Eliminar", style="Eliminar.TButton", command=self._eliminar_tarea
        )
        self.btn_eliminar.pack(side=tk.LEFT, padx=5)
        
        self.btn_limpiar = ttk.Button(
            frame_btns, text="Limpiar", style="Limpiar.TButton", command=self._limpiar_campos
        )
        self.btn_limpiar.pack(side=tk.RIGHT, padx=5)
        
        frame_tabla = tk.Frame(self, bg="#f4f4f9")
        frame_tabla.pack(pady=10, padx=10, fill="both", expand=True)
        
        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=("id", "descripcion", "estado"),
            show="headings"
        )
        
        self.tabla.heading("id", text="ID")
        self.tabla.heading("descripcion", text="Descripción")
        self.tabla.heading("estado", text="Estado")
        
        self.tabla.column("id", width=50, anchor="center")
        self.tabla.column("descripcion", width=500)
        self.tabla.column("estado", width=150, anchor="center")
        
        self.tabla.pack(fill="both", expand=True)
    
    # ==========================================================
    # ✅ REGISTRO DE EVENTOS (ACTUALIZADO SEMANA 16)
    # ==========================================================
    def _registrar_eventos(self):
        """
        Configura los manejadores de eventos usando .bind()
        REQUISITO SEMANA 16: Nuevos atajos de teclado
        """
        # Selección normal de fila
        self.tabla.bind("<<TreeviewSelect>>", self._seleccionar_fila)
        
        # ✅ ENTER en el campo de entrada -> agregar tarea
        self.ent_descripcion.bind("<Return>", self._evento_enter_agregar)
        
        # ✅ DOBLE CLIC en la tabla -> marcar completada
        self.tabla.bind("<Double-1>", self._evento_doble_click_completar)
        
        # ✅ DELETE -> eliminar seleccionado desde tabla
        self.tabla.bind("<Delete>", self._evento_delete_eliminar)
        
        # ✅ NUEVO SEMANA 16: Tecla "C" -> marcar completada
        self.bind("<c>", self._evento_tecla_c_completar)
        self.bind("<C>", self._evento_tecla_c_completar)
        
        # ✅ NUEVO SEMANA 16: Tecla "D" -> eliminar tarea
        self.bind("<d>", self._evento_tecla_d_eliminar)
        self.bind("<D>", self._evento_tecla_d_eliminar)
        
        # ✅ MODIFICADO SEMANA 16: Escape -> CERRAR aplicación (no solo limpiar)
        self.bind("<Escape>", self._evento_escape_cerrar)
        
        # Confirmar cierre de ventana
        self.protocol("WM_DELETE_WINDOW", self._cerrar_aplicacion)
    
    # ==========================================================
    # ✅ MANEJADORES DE EVENTOS (ACTUALIZADOS SEMANA 16)
    # ==========================================================
    def _evento_enter_agregar(self, event):
        self.lbl_estado.config(text="Evento Enter detectado: se intentará añadir la tarea.")
        self._agregar_tarea()
    
    def _evento_doble_click_completar(self, event):
        self.lbl_estado.config(text="Evento Doble Clic detectado: marcando tarea como completada.")
        self._marcar_completada()
    
    def _evento_delete_eliminar(self, event):
        self.lbl_estado.config(text="Evento Delete detectado: se intentará eliminar la tarea seleccionada.")
        self._eliminar_tarea()
    
    # ✅ NUEVO SEMANA 16: Tecla "C" para completar
    def _evento_tecla_c_completar(self, event):
        self.lbl_estado.config(text="Tecla 'C' detectada: marcando tarea como completada.")
        self._marcar_completada()
    
    # ✅ NUEVO SEMANA 16: Tecla "D" para eliminar
    def _evento_tecla_d_eliminar(self, event):
        self.lbl_estado.config(text="Tecla 'D' detectada: se intentará eliminar la tarea seleccionada.")
        self._eliminar_tarea()
    
    # ✅ MODIFICADO SEMANA 16: Escape para CERRAR (no solo limpiar)
    def _evento_escape_cerrar(self, event):
        self.lbl_estado.config(text="Tecla Escape detectada: cerrando la aplicación.")
        self._cerrar_aplicacion()
    
    # ==========================================================
    # MÉTODOS PRINCIPALES DEL CRUD
    # ==========================================================
    def _agregar_tarea(self):
        descripcion = self.ent_descripcion.get().strip()
        
        try:
            nueva_tarea = self.servicio.agregar_tarea(descripcion)
            self._actualizar_tabla()
            self._limpiar_campos()
            self.lbl_estado.config(text=f"Tarea #{nueva_tarea.id} añadida correctamente.")
            messagebox.showinfo("Éxito", f"Tarea #{nueva_tarea.id} registrada correctamente.")
        except ValueError as e:
            self.lbl_estado.config(text=f"Atención: {e}")
            messagebox.showwarning("Atención", str(e))
    
    def _marcar_completada(self):
        if not self._id_tarea_seleccionada:
            self.lbl_estado.config(text="Debe seleccionar una tarea para marcar como completada.")
            messagebox.showwarning("Atención", "Seleccione una tarea de la tabla para completar.")
            return
        
        try:
            self.servicio.marcar_completada(self._id_tarea_seleccionada)
            self._actualizar_tabla()
            self._limpiar_campos()
            self.lbl_estado.config(text="Tarea marcada como completada.")
            messagebox.showinfo("Éxito", "Tarea completada correctamente.")
        except ValueError as e:
            self.lbl_estado.config(text=f"Error: {e}")
            messagebox.showerror("Error", str(e))
    
    def _eliminar_tarea(self):
        if not self._id_tarea_seleccionada:
            self.lbl_estado.config(text="Debe seleccionar una tarea para eliminar.")
            messagebox.showwarning("Atención", "Seleccione una tarea de la tabla para eliminar.")
            return
        
        respuesta = messagebox.askyesno(
            "Confirmar",
            f"¿Seguro que desea eliminar la tarea #{self._id_tarea_seleccionada}?"
        )
        
        if respuesta:
            try:
                self.servicio.eliminar_tarea(self._id_tarea_seleccionada)
                self._actualizar_tabla()
                self._limpiar_campos()
                self.lbl_estado.config(text="Tarea eliminada correctamente.")
                messagebox.showinfo("Éxito", "Tarea eliminada.")
            except ValueError as e:
                self.lbl_estado.config(text=f"Error: {e}")
                messagebox.showerror("Error", str(e))
    
    def _limpiar_campos(self):
        self._id_tarea_seleccionada = None
        self.ent_descripcion.delete(0, tk.END)
        self.ent_descripcion.focus()
        self.tabla.selection_remove(self.tabla.selection())
    
    def _actualizar_tabla(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        for tarea in self.servicio.obtener_todos():
            estado_texto = "✓ Completada" if tarea.estado_completado else "○ Pendiente"
            item_id = self.tabla.insert("", tk.END, values=(tarea.id, tarea.descripcion, estado_texto))
            
            if tarea.estado_completado:
                self.tabla.item(item_id, tags=('completada',))
        
        self.tabla.tag_configure('completada', foreground='gray')
    
    def _seleccionar_fila(self, event):
        seleccion = self.tabla.selection()
        if seleccion:
            item = self.tabla.item(seleccion[0])
            valores = item["values"]
            self._id_tarea_seleccionada = int(valores[0])
            self.lbl_estado.config(text=f"Tarea #{valores[0]} seleccionada: {valores[1]}")
    
    def _cerrar_aplicacion(self):
        respuesta = messagebox.askyesno(
            "Salir",
            "¿Está seguro de que desea cerrar la aplicación?"
        )
        if respuesta:
            self.destroy()