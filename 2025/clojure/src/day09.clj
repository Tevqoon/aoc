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

