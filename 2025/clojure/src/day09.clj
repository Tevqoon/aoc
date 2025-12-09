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

;; We need to check whether the whole rectangle we're trying to calculate is within our polygon
;; In particular, we need to check whether each of the corners lies within it.
;; Our primitive operation is thus checking whether a point is contained therein

;; Apparently ray tracing should work. So far I've been struggling with using both horizontal and
;; vertical rays, especially given the fact that all of the points we're actually testing are boundary.
;; Looking at the problem again, it seems like we can solve this by using a combination of what we've
;; already been doing, namely to consider both horizontal and vertical edges.

;; In particular - while for a truly internal point it would suffice to look at vertical edges only,
;; since we're bound to cross it at some point anyway - if our point is on a horizontal edge,
;; it can happen that we cross two vertical edges like in _TT.

;; The easiest solution to try seems to try an or - check both horizontal and verticals, and check
;; whether at least one crosses

;; Seems like this still doesn't suffice, in particular breaking on the right-or-topmost elements
;; The dirtiest+easiest hack seems to be to send out more rays - left and down as well.

;; Given that we're checking all directions, I set all the intervals to open - we'll simply
;; catch that case elsewhere. Actually, it seems like this is insufficient as well.
;; Maybe the intervals should actually be half open?

;; This seems to be the answer - in particular, if we have a situation like _T, where a horizontal line
;; is split into 2 horizontal levels, then at the seam using fully opens will mean missing the point,
;; and fully closeds to count it twice. 

(defn cross? [[x y] [hv [a b] c]]
  (case hv
    :v (and (< x c) (<= a y) (< y b))
    :h (and (< y c) (<= a x) (< x b)) 
    ))

(defn cross-inv? [[x y] [hv [a b] c]]
  (case hv
    :v (and (> x c) (<= a y) (< y b))
    :h (and (> y c) (<= a x) (< x b))
    ))

(cross? [8 4] [:v [1 7] 11])
(cross? [11 1] [:v [1 7] 11])
(cross? [11 1] [:h [9 11] 7])

(defn in-poly?-dbg [edges point]
  (let [{hs :h vs :v} edges
        hor?          (filter (partial cross? point) hs)
        ver?          (filter (partial cross? point) vs)
        hori?         (filter (partial cross-inv? point) hs)
        veri?         (filter (partial cross-inv? point) vs)
        ]
    [hor? ver? hori? veri?]))

(defn in-poly? [edges point]
  (let [{hs :h vs :v} edges
        hor?          (odd? (count (filter (partial cross? point) hs)))
        ver?          (odd? (count (filter (partial cross? point) vs)))
        hori?         (odd? (count (filter (partial cross-inv? point) hs)))
        veri?         (odd? (count (filter (partial cross-inv? point) vs)))
        ]
    (or hor? ver? hori? veri?)))

(in-poly? sedg [7 7])
(in-poly?-dbg sedg [7 7])


(map (fn [x] [x (in-poly? sedg x)]) sample)
sample

(defn rec-in-poly? [edges [[x y] [x' y']]]
  (every? (partial in-poly? edges) [[x y] [x y'] [x' y] [x' y']]))

(defn part2 [points]
  (let [pairs (get-pairs points)
        edges (make-edges points)]
    (->>
      pairs
      (filter (partial rec-in-poly? edges))
      (map (partial apply area))
      (apply max)
      ;; (map (fn [pair] [pair (apply area pair)]))
      )))

(part2 sample)
(println (part2 input))

;; 3339072412 was too high
;; With the quadruple ray... i seem to get 4756718172, exactly the same answer as part 1. Not good.
;; With the half open interval hack: 4599890450... not encouraging given the previous was still too high.
