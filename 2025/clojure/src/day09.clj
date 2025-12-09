(ns day09
  (:require [clojure.string :as str]))

(defn parse [input]
  (->>
    input
    str/trim
    str/split-lines
    (map #(str/split % #","))
    (mapv (partial map parse-long))
    ))

(def sample (parse "7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3"))
(def input (parse (slurp "input/day09.txt")))

sample

(defn get-pairs [s]
  (let [v (vec s)]
    (for [i (range (count v))
          j (range (inc i) (count v))]
      [(v i) (v j)])))

(defn area [[x1 y1] [x2 y2]]
  (let [[x1 x2] (sort [x1 x2])
        [y1 y2] (sort [y1 y2])]
    (* (inc (- x2 x1)) (inc (- y2 y1)))
    ))

(defn part1 [points]
  (let [pairs (get-pairs points)]
    (->>
      pairs
      (map (partial apply area))
      (apply max)
      )))

(part1 sample)
(println (part1 input))

;; Part 2 stupid:
;; Function that tests if a point is within our shape,
;; then check whether all 4 corners (i.e. the 2 nongiven)
;; are as well

;; Assumption: Data is already oriented - neighboring entries are neighboring points

(defn make-edges [points]
  (->>
    (map
      (fn [[x y] [x' y']]
        (cond
          (= x x') [:v (sort [y y']) x]
          (= y y') [:h (sort [x x']) y]
          :else    (println "Something went wrong at points" [x y] [x' y'])
          ))
      points (conj (vec (rest points)) (first points)))
    (group-by first)))

(def sedg (make-edges sample))
sedg

(defn cross [[x y] [i [a b] c]]
  (case i
    :v (and (< x c) (< a y b)) ;check x on vert crossing
    :h (and (< y c) (< a x b)) ;check y on horz crossing
    ))

(defn odd-or-zero? [x]
  (or (odd? x) (zero? x)))

;; Count right rays
(defn in-poly? [edges [x y]]
  (let [{hs :h vs :v} edges
        hors          (count (filter (partial cross [x y]) hs))
        vrts          (count (filter (partial cross [x y]) vs))]
    (or
      (and (zero? hors) (odd? vrts))
      (and (odd? hors) (zero? vrts))
      (and (odd? hors) (odd? vrts)))))

(defn in-poly?-dbg [edges [x y]]
  (let [{hs :h vs :v} edges]
    [(filter (partial cross [x y]) hs)
     (filter (partial cross [x y]) vs)]
    ))

(defn rec-in-poly? [edges [[x y] [x' y']]]
  (every? (partial in-poly? edges) [[x y] [x y'] [x' y] [x' y']]))

(defn part2 [points]
  (let [edges (make-edges points)
        pairs (get-pairs points)]
    (->>
      pairs
      (filter (partial rec-in-poly? edges))
      (map (fn [pair] [(apply area pair) pair]))
      (map first)
      (apply max)
      )
    ))


(in-poly? sedg [9 5])
(in-poly? sedg [2 3])
(in-poly? sedg [2 5])
(in-poly? sedg [9 3])

(in-poly?-dbg sedg [11 7])

(part2 sample)
(println (part2 input))
