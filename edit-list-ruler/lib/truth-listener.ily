%% truth-listener.ily — the bench's answer key, taken from the engraving run itself.
%%
%% An engraver on every Voice that writes one tab-separated line per note and
%% rest event to <output-name>.notes:
%%   bar  measurePos(n/d)  grace(n/d)  voice  kind  step  alter(x2)  octave  log  dots  scale(n/d)  clefGlyph  clefPos  clefTransp  staff
%% plus "tie" lines at the moment a tie starts. `staff` (added Sat 2026-10-24,
%% step 1b) is the 1-based index of the note's Staff in creation order, which
%% is top-to-bottom in every score we render; single-staff pieces print 1. The PDF LilyPond renders in the
%% same run is therefore aligned with this file by construction.
\version "2.26.0"

#(define (truth-moment->string m)
   (string-append (number->string (ly:moment-main-numerator m)) "/"
                  (number->string (ly:moment-main-denominator m))))
#(define (truth-grace->string m)
   (string-append (number->string (ly:moment-grace-numerator m)) "/"
                  (number->string (ly:moment-grace-denominator m))))

#(define (truth-print engraver . values)
   (let* ((ctx (ly:translator-context engraver))
          (mom (ly:context-current-moment ctx))
          (bar (ly:context-property ctx 'currentBarNumber 0))
          (mpos (ly:context-property ctx 'measurePosition (ly:make-moment 0)))
          (voice (let ((id (ly:context-id ctx))) (if (string-null? id) "-" id)))
          (p (open-file (string-append (ly:parser-output-name) ".notes") "a")))
     (display (string-join
               (append (list (number->string bar)
                             (truth-moment->string mpos)
                             (truth-grace->string mom)
                             voice)
                       (map (lambda (x) (ly:format "~a" x)) values))
               "\t") p)
     (newline p)
     (close p)))

#(define truth-staff-counter 0)
#(define (truth-staff-of ctx)
   ;; walk up to the enclosing Staff (or its subclasses) and read the index set at initialize
   (let loop ((c ctx))
     (cond ((not (ly:context? c)) 0)
           ((ly:context-property c 'truthStaffIndex #f) => (lambda (x) x))
           (else (loop (ly:context-parent c))))))

#(define truth-staff-engraver
   (lambda (context)
     (make-engraver
      ((initialize engraver)
       (set! truth-staff-counter (+ truth-staff-counter 1))
       (ly:context-set-property! context 'truthStaffIndex truth-staff-counter)))))

#(set-object-property! 'truthStaffIndex 'translation-type? integer?)
#(set-object-property! 'truthStaffIndex 'translation-doc "bench: staff index in creation order")

#(define (truth-clef ctx)
   (let ((g (ly:context-property ctx 'clefGlyph "?"))
         (pos (ly:context-property ctx 'clefPosition 0))
         (tr (ly:context-property ctx 'clefTransposition 0)))
     (list g pos tr)))

#(define (truth-note engraver event)
   (let* ((pitch (ly:event-property event 'pitch))
          (dur (ly:event-property event 'duration))
          (ctx (ly:translator-context engraver))
          (clef (truth-clef ctx))
          (scale (ly:duration-scale dur)))
     (if (ly:pitch? pitch)
         (truth-print engraver "note"
                      (ly:pitch-notename pitch)
                      (* 2 (ly:pitch-alteration pitch))
                      (ly:pitch-octave pitch)
                      (ly:duration-log dur)
                      (ly:duration-dot-count dur)
                      (string-append (number->string (numerator scale)) "/" (number->string (denominator scale)))
                      (car clef) (cadr clef) (caddr clef)
                      (truth-staff-of ctx)))))

#(define (truth-rest engraver event)
   (let* ((dur (ly:event-property event 'duration))
          (ctx (ly:translator-context engraver))
          (clef (truth-clef ctx))
          (scale (ly:duration-scale dur)))
     (truth-print engraver "rest" "-" "-" "-"
                  (ly:duration-log dur)
                  (ly:duration-dot-count dur)
                  (string-append (number->string (numerator scale)) "/" (number->string (denominator scale)))
                  (car clef) (cadr clef) (caddr clef)
                  (truth-staff-of ctx))))

#(define (truth-tie engraver event)
   (truth-print engraver "tie"))

#(define truth-listener-engraver
   (make-engraver
    (listeners
     (note-event . truth-note)
     (rest-event . truth-rest)
     (tie-event . truth-tie))))

\layout {
  \context { \Voice \consists #truth-listener-engraver }
  \context { \Staff \consists #truth-staff-engraver }
  \context { \TabStaff \consists #truth-staff-engraver }
  \context { \RhythmicStaff \consists #truth-staff-engraver }
  \context { \DrumStaff \consists #truth-staff-engraver }
}
