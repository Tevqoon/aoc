(ns day05
  (:require [clojure.string :as str]))

(defn parse-interval [line]
  (mapv parse-long (str/split line #"-")))

(defn parse [input]
  (let [input            (str/trim input)
        [intervals nums] (mapv str/split-lines (str/split input #"\n\n"))
        intervals        (mapv parse-interval intervals)
        nums             (mapv parse-long nums)]
    [intervals nums]))

(def sample
  (parse "3-5
10-14
16-20
12-18

1
5
8
11
17
32"))

sample

(def input (parse (slurp "input/day05.txt")))

(defn in-interval? [x [a b]]
  (<= a x b))

(defn in-any-interval? [intervals x]
  (some (partial in-interval? x) intervals))

(defn part1 [[intervals numbers]]
  (count (filter (partial in-any-interval? intervals) numbers)))

(part1 sample)
(part1 input)

;; For part 2, we need to merge the intervals. There's about 200, so the naive solution
;; of a list of intervals with insertion of the intersecting intervals should work, if slowly.

;; To insert:
;; 1. traverse the interval list and find all of the ones intersecting the new ones
;; 2. remove them from the list
;; 3. merge all of them
;; 4. add back only the new element

(defn merge-intersecting-intervals [& intervals]
  (let [numbers (flatten intervals)
        a       (apply min numbers)
        b       (apply max numbers)]
    [a b]))

(defn intersecting? [[a b] [c d]]
  (or (<= c b d) (<= c a d) (<= a c b) (<= a d b)))

(defn insert-interval [intervals interval]
  (let [{intersecting true, noninter false}
        (group-by (partial intersecting? interval) intervals)]
    (conj noninter (apply merge-intersecting-intervals interval intersecting))))

(defn part2 [[intervals numbers]]
  (->> (reduce insert-interval [] intervals)
    (map (fn [[a b]] (inc (- b a))))
    (apply +)))

(part2 sample)
(println (part2 input))
