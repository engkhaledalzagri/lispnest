;;; =====================================================================
;;; CoordExport.lsp - Export picked point coordinates to CSV
;;; CAD Lisp free AutoLISP utility, compatible with AutoCAD software
;;; (AutoCAD 2018 or later, Windows). Not affiliated with Autodesk.
;;; Version : 1.0.0
;;; Command : COORX
;;; Usage   : Type COORX, choose the axis convention, then click
;;;           points in order. Each point is labelled P1, P2, ...
;;;           in the drawing. Press Enter to finish picking, then
;;;           confirm the CSV file path. The CSV opens directly in
;;;           Excel and most survey/total-station software.
;;; Notes   : Axis convention is asked explicitly and never swapped
;;;           silently: XY writes columns Point,X,Y with X (Easting)
;;;           first as picked; YX writes Point,Y,X for workflows
;;;           that expect Northing first. Coordinates are in the
;;;           current UCS, 3 decimals. An existing file at the
;;;           chosen path is overwritten. Labels are one UNDO step;
;;;           the drawing itself is not saved.
;;; License : Free to use and share. No warranty; verify exported
;;;           coordinates before setting out or construction.
;;; =====================================================================
(vl-load-com)

;; CSV header for the chosen convention.
(defun coorx:header (convention)
  (if (= convention "YX") "Point,Y,X" "Point,X,Y"))

;; One CSV row: name plus coordinates in the chosen column order.
(defun coorx:row (name pt convention)
  (if (= convention "YX")
    (strcat name "," (rtos (cadr pt) 2 3) "," (rtos (car pt) 2 3))
    (strcat name "," (rtos (car pt) 2 3) "," (rtos (cadr pt) 2 3))))

(defun c:COORX (/ *error* oldecho undo-open height convention pt pts
                  count done name default-path path fh i)
  (setq oldecho (getvar "CMDECHO"))
  (defun *error* (msg)
    (setvar "CMDECHO" oldecho)
    (if undo-open (command "_.UNDO" "_End"))
    (if (and msg (not (member msg '("Function cancelled" "quit / exit abort"))))
      (princ (strcat "\nCOORX error: " msg))
      (princ "\nCOORX cancelled."))
    (princ))
  (initget "XY YX")
  (setq convention
    (getkword
      "\nCOORX - axis convention [XY = X/Easting first, YX = Y/Northing first] <XY>: "))
  (if (not convention) (setq convention "XY"))
  (princ (strcat "\nCOORX: convention " convention " selected, CSV columns will be "
                 (coorx:header convention) "."))
  (setq height (getvar "TEXTSIZE"))
  (if (or (not (numberp height)) (<= height 0.0)) (setq height 0.25))
  (setvar "CMDECHO" 0)
  (command "_.UNDO" "_Begin")
  (setq undo-open T)
  (setq pts nil count 0 done nil)
  (while (not done)
    (setq pt (getpoint
               (strcat "\nPick point P" (itoa (1+ count))
                       " <Enter to finish>: ")))
    (if (not pt)
      (setq done T)
      (progn
        (setq count (1+ count)
              name  (strcat "P" (itoa count))
              pts   (cons pt pts))
        (entmake
          (list '(0 . "TEXT")
                (cons 10 (list (+ (car pt) (* 0.3 height))
                               (cadr pt)
                               (cond ((caddr pt)) (0.0))))
                (cons 11 (list (+ (car pt) (* 0.3 height))
                               (cadr pt)
                               (cond ((caddr pt)) (0.0))))
                (cons 40 height)
                (cons 1 name)
                (cons 7 (getvar "TEXTSTYLE"))
                (cons 50 0.0)
                '(72 . 0)           ; horizontal: left
                '(73 . 2))))))      ; vertical: middle
  (command "_.UNDO" "_End")
  (setq undo-open nil)
  (setvar "CMDECHO" oldecho)
  (if (zerop count)
    (princ "\nCOORX: no points picked, nothing exported.")
    (progn
      (setq pts (reverse pts)
            default-path
              (if (and (getvar "DWGPREFIX") (/= (getvar "DWGPREFIX") ""))
                (strcat (getvar "DWGPREFIX") "coords.csv")
                "C:/Users/Public/coords.csv"))
      (setq path
        (getstring T
          (strcat "\nCOORX - CSV file path (existing file is overwritten) <"
                  default-path ">: ")))
      (if (or (not path) (= path "")) (setq path default-path))
      (setq fh (open path "w"))
      (if (not fh)
        (princ
          (strcat "\nCOORX ERROR: could not open \"" path
                  "\" for writing. Check the folder exists and the file"
                  " is not open in Excel. Point labels were kept in"
                  " the drawing; run COORX again to retry export."))
        (progn
          (write-line (coorx:header convention) fh)
          (setq i 0)
          (foreach pt pts
            (setq i (1+ i))
            (write-line (coorx:row (strcat "P" (itoa i)) pt convention) fh))
          (close fh)
          (princ
            (strcat "\nCOORX done: " (itoa count)
                    " point(s) exported with convention " convention
                    " (columns " (coorx:header convention) ") to:\n"
                    path))))))
  (princ))

(princ "\nCoordExport 1.0.0 loaded. Type COORX to export point coordinates to CSV.")
(princ)
