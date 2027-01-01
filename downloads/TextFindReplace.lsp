;;; =====================================================================
;;; TextFindReplace.lsp - Find and replace in TEXT / MTEXT objects
;;; CAD Lisp free AutoLISP utility, compatible with AutoCAD software
;;; (AutoCAD 2018 or later, Windows). Not affiliated with Autodesk.
;;; Version : 1.0.0
;;; Command : TFR
;;; Usage   : Type TFR, enter the text to find and the replacement
;;;           (spaces allowed; empty replacement deletes the found
;;;           text), then choose scope: All TEXT/MTEXT in the current
;;;           space, or Select objects yourself.
;;; Notes   : Matching is CASE-SENSITIVE. MTEXT containing formatting
;;;           codes (a backslash, e.g. font/colour overrides) is
;;;           skipped and reported, so formatting is never corrupted.
;;;           Objects on locked layers are skipped and reported.
;;;           The whole run is one UNDO step; the drawing is not saved.
;;; License : Free to use and share. No warranty; check results before
;;;           issuing drawings.
;;; =====================================================================
(vl-load-com)

;; Replace every non-overlapping occurrence of FIND in STR.
;; Returns (new-string . replacement-count). Case-sensitive.
(defun tfr:replace (str find repl / pos count out flen)
  (setq count 0 out "" flen (strlen find))
  (while (setq pos (vl-string-search find str))
    (setq out   (strcat out (substr str 1 pos) repl)
          str   (substr str (+ pos flen 1))
          count (1+ count)))
  (cons (strcat out str) count))

(defun tfr:layer-locked-p (layer / rec)
  (setq rec (tblsearch "LAYER" layer))
  (and rec (not (zerop (logand 4 (cond ((cdr (assoc 70 rec))) (0)))))))

;; Full MTEXT string: group 3 chunks followed by group 1 tail.
(defun tfr:mtext-string (elist / s pair)
  (setq s "")
  (foreach pair elist
    (if (= (car pair) 3) (setq s (strcat s (cdr pair)))))
  (strcat s (cond ((cdr (assoc 1 elist))) (""))))

;; Rebuild an MTEXT entity list with NEWSTR, chunking into group 3
;; pieces of at most 250 characters plus a group 1 tail.
(defun tfr:mtext-rebuild (elist newstr / chunks out pair inserted)
  (setq chunks nil)
  (while (> (strlen newstr) 250)
    (setq chunks (cons (cons 3 (substr newstr 1 250)) chunks)
          newstr (substr newstr 251)))
  (setq chunks (append (reverse chunks) (list (cons 1 newstr)))
        out nil inserted nil)
  (foreach pair elist
    (cond
      ((member (car pair) '(1 3))
       (if (not inserted)
         (setq out (append out chunks) inserted T)))
      (T (setq out (append out (list pair))))))
  out)

(defun c:TFR (/ *error* oldecho undo-open find repl scope ss i ename elist typ
                layer result changed replacements skipped-fmt
                skipped-locked unchanged)
  (setq oldecho (getvar "CMDECHO"))
  (defun *error* (msg)
    (setvar "CMDECHO" oldecho)
    (if undo-open (command "_.UNDO" "_End"))
    (if (and msg (not (member msg '("Function cancelled" "quit / exit abort"))))
      (princ (strcat "\nTFR error: " msg))
      (princ "\nTFR cancelled."))
    (princ))
  (setq find (getstring T "\nTFR - text to find (case-sensitive): "))
  (if (or (not find) (= find ""))
    (princ "\nTFR: nothing to find, cancelled.")
    (progn
      (setq repl (getstring T "\nTFR - replace with (Enter = delete found text): "))
      (if (not repl) (setq repl ""))
      (initget "All Select")
      (setq scope (getkword "\nTFR - scope [All in current space/Select] <Select>: "))
      (setq ss
        (if (= scope "All")
          (ssget "_X" (list '(0 . "TEXT,MTEXT") (cons 410 (getvar "CTAB"))))
          (progn
            (princ "\nTFR: select TEXT/MTEXT objects.")
            (ssget '((0 . "TEXT,MTEXT"))))))
      (if (not ss)
        (princ "\nTFR: no TEXT/MTEXT selected.")
        (progn
          (setvar "CMDECHO" 0)
          (command "_.UNDO" "_Begin")
          (setq undo-open T)
          (setq i 0 changed 0 replacements 0
                skipped-fmt 0 skipped-locked 0 unchanged 0)
          (repeat (sslength ss)
            (setq ename (ssname ss i)
                  i     (1+ i)
                  elist (entget ename)
                  typ   (cdr (assoc 0 elist))
                  layer (cond ((cdr (assoc 8 elist))) ("0")))
            (cond
              ((tfr:layer-locked-p layer)
               (setq skipped-locked (1+ skipped-locked)))
              ((and (= typ "MTEXT")
                    (vl-string-search "\\" (tfr:mtext-string elist)))
               (setq skipped-fmt (1+ skipped-fmt)))
              (T
               (setq result
                 (tfr:replace
                   (if (= typ "MTEXT")
                     (tfr:mtext-string elist)
                     (cond ((cdr (assoc 1 elist))) ("")))
                   find repl))
               (if (zerop (cdr result))
                 (setq unchanged (1+ unchanged))
                 (progn
                   (entmod
                     (if (= typ "MTEXT")
                       (tfr:mtext-rebuild elist (car result))
                       (subst (cons 1 (car result)) (assoc 1 elist) elist)))
                   (entupd ename)
                   (setq changed      (1+ changed)
                         replacements (+ replacements (cdr result))))))))
          (command "_.UNDO" "_End")
          (setq undo-open nil)
          (setvar "CMDECHO" oldecho)
          (princ
            (strcat "\nTFR done: " (itoa changed) " object(s) changed, "
                    (itoa replacements) " replacement(s), "
                    (itoa unchanged) " unchanged, "
                    (itoa skipped-fmt) " formatted MTEXT skipped, "
                    (itoa skipped-locked) " on locked layers skipped."))))))
  (princ))

(princ "\nTextFindReplace 1.0.0 loaded. Type TFR to find and replace text.")
(princ)
