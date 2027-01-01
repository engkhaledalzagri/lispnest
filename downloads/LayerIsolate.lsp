;;; =====================================================================
;;; LayerIsolate.lsp - Isolate layers of selected objects, then restore
;;; CAD Lisp free AutoLISP utility | AutoCAD 2018+ (Windows)
;;; Version : 1.0.0
;;; Version : 1.0.0
;;; Commands: LISO   - select objects; every layer NOT used by the
;;;                    selection is turned OFF (not frozen). The layer
;;;                    on/off + freeze state and the current layer are
;;;                    remembered first.
;;;           LISOFF - restore the remembered layer state exactly.
;;; Notes   : Running LISO again before LISOFF keeps the ORIGINAL saved
;;;           state, so one LISOFF always returns to how things were.
;;;           The whole operation is one UNDO group. Nothing is saved.
;;; License : Free to use and share. No warranty.
;;; =====================================================================
(vl-load-com)

(setq *liso-saved* nil    ; list of (layername on-p freeze-p)
      *liso-clayer* nil)  ; remembered current layer

(defun liso:doc ()
  (vla-get-ActiveDocument (vlax-get-acad-object)))

(defun liso:save-state (/ layers)
  (setq layers (vla-get-Layers (liso:doc))
        *liso-saved* nil
        *liso-clayer* (getvar "CLAYER"))
  (vlax-for lay layers
    (setq *liso-saved*
      (cons (list (vla-get-Name lay)
                  (= (vla-get-LayerOn lay) :vlax-true)
                  (= (vla-get-Freeze lay) :vlax-true))
            *liso-saved*))))

(defun c:LISO (/ *error* ss i keep layname layers lay)
  (setq *error*
    '(lambda (msg)
       (vl-catch-all-apply 'vla-EndUndoMark (list (liso:doc)))
       (if (and msg (/= msg "Function cancelled"))
         (princ (strcat "\nLISO error: " msg
                        " | Type LISOFF to restore layers.")))
       (princ)))
  (princ "\nLISO: select objects whose layers should stay visible.")
  (setq ss (ssget) i 0 keep nil)
  (if (not ss)
    (princ "\nLISO: nothing selected; layers unchanged.")
    (progn
      (repeat (sslength ss)
        (setq layname (cdr (assoc 8 (entget (ssname ss i)))) i (1+ i))
        (if (not (member layname keep))
          (setq keep (cons layname keep))))
      (vl-catch-all-apply 'vla-StartUndoMark (list (liso:doc)))
      (if (not *liso-saved*)
        (liso:save-state))
      ;; Current layer must be one of the kept layers before switching
      ;; others off (AutoCAD cannot turn off the current layer).
      (if (not (member (getvar "CLAYER") keep))
        (setvar "CLAYER" (car keep)))
      (setq layers (vla-get-Layers (liso:doc)))
      (vlax-for lay layers
        (if (member (vla-get-Name lay) keep)
          (progn
            (vl-catch-all-apply 'vla-put-Freeze (list lay :vlax-false))
            (vl-catch-all-apply 'vla-put-LayerOn (list lay :vlax-true)))
          (vl-catch-all-apply 'vla-put-LayerOn (list lay :vlax-false))))
      (vl-catch-all-apply 'vla-EndUndoMark (list (liso:doc)))
      (princ (strcat "\nLISO: kept " (itoa (length keep))
                     " layer(s) visible; all others turned OFF."
                     " Type LISOFF to restore."))))
  (princ))

(defun c:LISOFF (/ *error* layers lay entry)
  (setq *error*
    '(lambda (msg)
       (vl-catch-all-apply 'vla-EndUndoMark (list (liso:doc)))
       (if (and msg (/= msg "Function cancelled"))
         (princ (strcat "\nLISOFF error: " msg)))
       (princ)))
  (if (not *liso-saved*)
    (princ "\nLISOFF: no saved layer state. Run LISO first.")
    (progn
      (vl-catch-all-apply 'vla-StartUndoMark (list (liso:doc)))
      (setq layers (vla-get-Layers (liso:doc)))
      (foreach entry *liso-saved*
        (setq lay (vl-catch-all-apply 'vla-Item (list layers (car entry))))
        (if (not (vl-catch-all-error-p lay))
          (progn
            ;; Thaw before switching on; freeze last to avoid conflicts
            ;; with the current layer.
            (if (not (caddr entry))
              (vl-catch-all-apply 'vla-put-Freeze (list lay :vlax-false)))
            (vl-catch-all-apply 'vla-put-LayerOn
              (list lay (if (cadr entry) :vlax-true :vlax-false))))))
      ;; Restore frozen layers (never the current one).
      (foreach entry *liso-saved*
        (if (and (caddr entry) (/= (car entry) (getvar "CLAYER")))
          (progn
            (setq lay (vl-catch-all-apply 'vla-Item (list layers (car entry))))
            (if (not (vl-catch-all-error-p lay))
              (vl-catch-all-apply 'vla-put-Freeze (list lay :vlax-true))))))
      (if (and *liso-clayer* (tblsearch "LAYER" *liso-clayer*))
        (setvar "CLAYER" *liso-clayer*))
      (setq *liso-saved* nil *liso-clayer* nil)
      (vl-catch-all-apply 'vla-EndUndoMark (list (liso:doc)))
      (princ "\nLISOFF: layer state restored.")))
  (princ))

(princ "\nLayerIsolate loaded. Type LISO to isolate, LISOFF to restore.")
(princ)
