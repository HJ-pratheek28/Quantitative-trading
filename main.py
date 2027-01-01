"""End-to-end training pipeline for Linear Regression From Scratch.

Pipeline flow:
    Synthetic Dataset Generation -> Save/Load CSV (Pandas)
      -> Manual Train/Test Split (NumPy)
      -> Parameter Initialization
      -> Numerical Finite-Difference Gradient Check
      -> Training via Manual Full-Batch Gradient Descent
      -> Evaluation on Unseen Test Data (MSE, RMSE, MAE, R^2)
      -> Multivariate Extension (Y = XW + b) with Feature Standardization
      -> Visualization Gallery (saved to outputs/)
      -> Experiments 1 through 5
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

from data.generate_data import (
    generate_linear_data,
    generate_multivariate_linear_data,
    save_dataset_csv,
)
from data.load_data import (
    fit_scaler,
    load_dataset_csv,
    train_test_split,
    transform_scaler,
    unscale_parameters,
)
from evaluation.metrics import evaluate_regression
from experiments.analytical_vs_gradient import run_analytical_vs_gradient_experiment
from experiments.learning_rate import run_learning_rate_experiment
from experiments.training_analysis import run_all_training_analyses
from model.linear_regression import LinearRegression, numerical_gradient_check
from optimizer.gradient_descent import GradientDescent
from visualization.plots import (
    plot_actual_vs_predicted,
    plot_dataset_scatter,
    plot_fitted_line,
    plot_initial_prediction,
    plot_loss_curve,
    plot_multivariate_actual_vs_predicted,
    plot_parameter_convergence,
    plot_residual_distribution,
)


def run_simple_pipeline(
    dataset_dir: Path,
    output_dir: Path,
    seed: int = 42,
) -> dict[str, object]:
    """Run the complete single-feature linear regression training pipeline."""
    true_weight = 3.5
    true_bias = 7.0
    noise_std = 2.5

    print("=" * 72)
    print("LINEAR REGRESSION FROM SCRATCH — END-TO-END PIPELINE")
    print("=" * 72)

    # 1. Generate and persist synthetic dataset, then reload via Pandas.
    csv_path = dataset_dir / "synthetic_simple.csv"
    X_gen, y_gen = generate_linear_data(
        n_samples=200,
        true_weight=true_weight,
        true_bias=true_bias,
        noise_std=noise_std,
        seed=seed,
    )
    save_dataset_csv(X_gen, y_gen, csv_path, feature_names=["x"], target_name="y")
    X, y, feature_names = load_dataset_csv(csv_path, target_column="y")

    print("\n[1] Dataset Loaded")
    print(f"    Source CSV    : {csv_path}")
    print(f"    Feature names : {feature_names}")
    print(f"    Shapes        : X = {X.shape}, y = {y.shape}")
    print(f"    True equation : y = {true_weight:.2f} * x + {true_bias:.2f} + N(0, {noise_std:.2f}^2)")

    # 2. Plot raw dataset before training.
    plot_dataset_scatter(
        X[:, 0],
        y,
        output_dir / "01_dataset_scatter.png",
        true_weight=true_weight,
        true_bias=true_bias,
    )

    # 3. Manual train/test split (80% train, 20% unseen test).
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=True, seed=seed
    )
    print("\n[2] Train/Test Split")
    print(f"    X_train = {X_train.shape}, y_train = {y_train.shape}")
    print(f"    X_test  = {X_test.shape}, y_test  = {y_test.shape}")

    # 4. Initialize parameters and verify analytical gradients numerically.
    model = LinearRegression(n_features=1, init_method="zeros", seed=seed)
    init_w = float(model.weights[0])
    init_b = float(model.bias)
    init_mse = model.compute_loss(X_train, y_train)

    ana_gw, ana_gb = model.compute_gradients(X_train, y_train)
    num_gw, num_gb = numerical_gradient_check(X_train, y_train, model.weights, model.bias)
    print("\n[3] Initialization & Numerical Gradient Check")
    print(f"    Initial params     : w0 = {init_w:.4f}, b0 = {init_b:.4f}")
    print(f"    Initial train MSE  : {init_mse:.4f}")
    print(f"    Analytical dJ/dw   : {ana_gw[0]:.8f} | Numerical: {num_gw[0]:.8f} | Diff: {abs(ana_gw[0] - num_gw[0]):.2e}")
    print(f"    Analytical dJ/db   : {ana_gb:.8f} | Numerical: {num_gb:.8f} | Diff: {abs(ana_gb - num_gb):.2e}")

    plot_initial_prediction(
        X_train[:, 0],
        y_train,
        init_w,
        init_b,
        init_mse,
        output_dir / "02_initial_prediction.png",
    )

    # 5. Train using manual batch gradient descent.
    optimizer = GradientDescent(learning_rate=0.02, n_iterations=2000, tol=1e-10)
    result = model.fit(X_train, y_train, optimizer=optimizer)
    learned_w = float(model.weights[0])
    learned_b = float(model.bias)

    print("\n[4] Training Summary (Batch Gradient Descent)")
    print(f"    Stop reason        : {result.stop_reason}")
    print(f"    Iterations run     : {result.iterations_run}")
    print(f"    Learned params     : w = {learned_w:.4f} (true: {true_weight:.4f}), b = {learned_b:.4f} (true: {true_bias:.4f})")
    print(f"    Final train MSE    : {result.loss_history[-1]:.4f}")

    # 6. Evaluate on unseen test data.
    y_test_pred = model.predict(X_test)
    train_metrics = evaluate_regression(y_train, model.predict(X_train))
    test_metrics = evaluate_regression(y_test, y_test_pred)

    print("\n[5] Evaluation Metrics")
    print(f"    Train -> MSE: {train_metrics['mse']:.4f} | RMSE: {train_metrics['rmse']:.4f} | MAE: {train_metrics['mae']:.4f} | R^2: {train_metrics['r2']:.4f}")
    print(f"    Test  -> MSE: {test_metrics['mse']:.4f} | RMSE: {test_metrics['rmse']:.4f} | MAE: {test_metrics['mae']:.4f} | R^2: {test_metrics['r2']:.4f}")

    # 7. Save core visualizations.
    plot_fitted_line(
        X_train[:, 0],
        y_train,
        X_test[:, 0],
        y_test,
        learned_w,
        learned_b,
        output_dir / "03_final_fitted_line.png",
        true_weight=true_weight,
        true_bias=true_bias,
        test_r2=test_metrics["r2"],
    )
    plot_loss_curve(
        result.loss_history,
        output_dir / "04_loss_vs_iterations.png",
        learning_rate=optimizer.learning_rate,
    )
    plot_actual_vs_predicted(
        y_test,
        y_test_pred,
        test_metrics["r2"],
        output_dir / "06_actual_vs_predicted.png",
    )
    plot_residual_distribution(
        y_test,
        y_test_pred,
        output_dir / "07_residual_distribution.png",
    )
    plot_parameter_convergence(
        result.weights_history,
        result.bias_history,
        output_dir / "08_parameter_convergence.png",
        X_train=X_train,
        y_train=y_train,
        true_weight=true_weight,
        true_bias=true_bias,
    )

    return {
        "learned_weight": learned_w,
        "learned_bias": learned_b,
        "iterations_run": result.iterations_run,
        "train_metrics": train_metrics,
        "test_metrics": test_metrics,
    }


def run_multivariate_demo(
    dataset_dir: Path,
    output_dir: Path,
    seed: int = 42,
) -> dict[str, object]:
    """Demonstrate Y_hat = XW + b with feature standardization and inverse scaling."""
    true_weights = np.array([2.5, -1.8, 0.5], dtype=np.float64)
    true_bias = 4.0
    noise_std = 1.5

    csv_path = dataset_dir / "synthetic_multivariate.csv"
    X_gen, y_gen = generate_multivariate_linear_data(
        n_samples=300,
        true_weights=true_weights,
        true_bias=true_bias,
        noise_std=noise_std,
        feature_scales=[1.0, 5.0, 20.0],
        seed=seed,
    )
    save_dataset_csv(
        X_gen, y_gen, csv_path, feature_names=["x1", "x2", "x3"], target_name="y"
    )
    X, y, feature_names = load_dataset_csv(csv_path, target_column="y")

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, seed=seed)

    # Fit scaler strictly on training data to avoid data leakage.
    mean, std = fit_scaler(X_train)
    X_train_s = transform_scaler(X_train, mean, std)
    X_test_s = transform_scaler(X_test, mean, std)

    model = LinearRegression(n_features=3, init_method="zeros", seed=seed)
    optimizer = GradientDescent(learning_rate=0.1, n_iterations=1000, tol=1e-12)
    result = model.fit(X_train_s, y_train, optimizer=optimizer)

    w_raw, b_raw = unscale_parameters(model.weights, model.bias, mean, std)
    y_test_pred = model.predict(X_test_s)
    test_metrics = evaluate_regression(y_test, y_test_pred)

    print("\n" + "=" * 72)
    print("MULTIVARIATE LINEAR REGRESSION DEMO (Y_hat = XW + b)")
    print("=" * 72)
    print(f"    Source CSV         : {csv_path}")
    print(f"    Features           : {feature_names} (scales ~ [1, 5, 20])")
    print(f"    Stop reason        : {result.stop_reason}")
    print(f"    True weights / b   : {true_weights} / {true_bias:.4f}")
    print(f"    Learned (unscaled) : {np.round(w_raw, 4)} / {b_raw:.4f}")
    print(
        f"    Test metrics       : MSE={test_metrics['mse']:.4f} | "
        f"RMSE={test_metrics['rmse']:.4f} | MAE={test_metrics['mae']:.4f} | "
        f"R^2={test_metrics['r2']:.4f}"
    )

    plot_multivariate_actual_vs_predicted(
        y_test,
        y_test_pred,
        test_metrics["r2"],
        output_dir / "09_multivariate_actual_vs_predicted.png",
    )

    return {
        "learned_weights": w_raw.tolist(),
        "learned_bias": b_raw,
        "test_metrics": test_metrics,
        "iterations_run": result.iterations_run,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run Linear Regression From Scratch pipeline and experiments."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("outputs"),
        help="Directory where generated plots will be saved (default: outputs).",
    )
    parser.add_argument(
        "--dataset-dir",
        type=Path,
        default=Path("data/datasets"),
        help="Directory where generated CSV datasets will be saved (default: data/datasets).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for reproducible results (default: 42).",
    )
    parser.add_argument(
        "--skip-experiments",
        action="store_true",
        help="Run only the core simple and multivariate pipelines without Experiments 1-5.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    args.dataset_dir.mkdir(parents=True, exist_ok=True)

    run_simple_pipeline(args.dataset_dir, args.output_dir, seed=args.seed)
    run_multivariate_demo(args.dataset_dir, args.output_dir, seed=args.seed)

    if not args.skip_experiments:
        print("\n" + "=" * 72)
        print("RUNNING EXPERIMENTS 1 TO 5")
        print("=" * 72)
        run_learning_rate_experiment(output_dir=args.output_dir, seed=args.seed)
        run_all_training_analyses(output_dir=args.output_dir, seed=args.seed)
        run_analytical_vs_gradient_experiment(output_dir=args.output_dir, seed=args.seed)

    saved_plots = sorted(args.output_dir.glob("*.png"))
    print("\n" + "=" * 72)
    print(f"COMPLETE — Saved {len(saved_plots)} visualization(s) to '{args.output_dir}/'")
    for path in saved_plots:
        print(f"  - {path}")
    print("=" * 72)


if __name__ == "__main__":
    main()
