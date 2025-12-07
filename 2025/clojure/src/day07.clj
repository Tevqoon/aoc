(ns day07
  (:require [clojure.string :as str])
  (:require [clojure.set :as set]))

(defn parse [input]
  (let [[start & lines] (str/split-lines (str/trim input))
        splits          (set
                          (for [[x row] (map-indexed vector lines)
                                [y ch]  (map-indexed vector row)
                                :when   (= ch \^)]
                            [x y]))
        starty          (first (for [[y ch] (map-indexed vector start)
                                     :when  (= ch \S)]
                                 y))]
    [#{[0 starty]} splits]))

(def sample (parse ".......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
..............."))
(def input (parse (slurp "input/day07.txt")))


(defn step-point [grid [x y]]
  (if (contains? grid [x y])
    [1 #{[(inc x) (inc y)] [(inc x) (dec y)]}]
    [0 #{[(inc x) y]}]
    ))

(defn step [grid [total points]]
  (let [stepped         (map (partial step-point grid) points)
        [counts points] (apply map vector stepped)
        total           (+ total (apply + counts))
        points          (apply set/union points)
        ]
    [total points]
    ))

sample

(->> [0 #{[0 7]}]
  (step (second sample))
  (step (second sample))
  (step (second sample))
  )

(defn part1 [[start grid]]
  (let [n (count grid)]
    (first (nth (iterate (partial step grid) [0 start]) n))))

(part1 sample)
(println (part1 input))

