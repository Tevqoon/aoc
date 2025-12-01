(ns day01
  (:require [clojure.string :as str]))

(defn parseline [line]
  (let [first-char (first line)
        num        (parse-long (subs line 1))]
    (case first-char
      \R num
      \L (* num -1))))

(def inputlines
  (->>
    (slurp "input/day01.txt")
    (str/split-lines)
    (map parseline)
    ))

;; Basic version with generic lispisms
;; (defn part1 [steps]
;;   (defn aux [steps dial nulls]
;;     (if (empty? steps)
;;       nulls
;;       (let [step (first steps)
;;             new-dial (mod (+ dial step 100) 100)]
;;         (if (= 0 new-dial)
;;           (aux (rest steps) new-dial (+ 1 nulls))
;;           (aux (rest steps) new-dial nulls)))))
;;   (aux steps 50 0))

;; Using recur
(defn part1 [steps]
  (loop [remaining steps
         dial      50
         nulls     0]
    (if-let [[step & remaining] remaining]
      (let [new-dial (mod (+ dial step 100) 100)]
        (recur remaining
          new-dial
          (if (zero? new-dial) (inc nulls) nulls)))
      nulls)))

(part1 inputlines)
